import os
import re
import time
import requests
import google.generativeai as genai
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from datetime import datetime,timezone
import markdown
import json
import inspect
import sys

# 加载环境变量
load_dotenv()

# 配置 Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

# Gemini 模型（按优先级）：免费额度按模型分别计算
# gemini-3.5-flash-lite / gemini-3.1-flash-lite 各 500 次/天（免费档），
# 而原来的 gemini-3-flash-preview / gemini-2.5-flash 只有 20 次/天。
# 两个 Lite 模型轮换，合计 1000 次/天，足够 100 篇 x 1 次调用。
MODEL_PRIORITY = ['gemini-3.5-flash-lite', 'gemini-3.1-flash-lite']

def fetch_top_stories(limit=100):
    """获取 Hacker News 上的热门文章链接"""
    print(f"正在获取 Hacker News 上的前 {limit} 篇热门文章...")
    
    hn_url = "https://news.ycombinator.com/news?p="
    stories = []
    page = 1
    headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'}

    while len(stories) < limit:
        # 每页最多重试 3 次：HN 偶尔返回非 200（限流/拦截），以前是直接按空页面解析、悄悄返回 0 篇
        soup = None
        for attempt in range(1, 4):
            try:
                response = requests.get(f"{hn_url}{page}", headers=headers, timeout=30)
                if response.status_code != 200:
                    print(f"第 {page} 页请求失败，状态码: {response.status_code}，重试 ({attempt}/3)...")
                    time.sleep(5 * attempt)
                    continue
                soup = BeautifulSoup(response.text, 'html.parser')
                break
            except Exception as e:
                print(f"第 {page} 页请求异常: {e}，重试 ({attempt}/3)...")
                time.sleep(5 * attempt)
        if soup is None:
            print(f"第 {page} 页 3 次重试都失败，停止抓取，已拿到 {len(stories)} 篇。")
            break
        
        # 获取文章标题和链接
        items = soup.select('tr.athing')
        for item in items:
            if len(stories) >= limit:
                break
                
            title_element = item.select_one('span.titleline > a')
            if not title_element:
                continue
                
            title = title_element.text
            url = title_element.get('href')
            
            # 跳过 Hacker News 内部链接
            if url.startswith('item?id='):
                continue
                
            # 确保 URL 是完整的
            if not url.startswith(('http://', 'https://')):
                continue
                
            stories.append({
                'id': item['id'],
                'title': title,
                'url': url
            })
        
        page += 1
        if page > 4:  # 通常前 4 页就能获取 100 篇文章
            break
            
        time.sleep(2)  # 避免请求过于频繁
    
    return stories[:limit]

def extract_article_content(url):
    """提取文章内容"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Cache-Control': 'max-age=0'
        }
        
        # 增加超时时间
        response = requests.get(url, headers=headers, timeout=15)
        
        # 检查响应状态
        if response.status_code != 200:
            print(f"获取文章失败，状态码: {response.status_code}")
            return ""
            
        # 尝试检测编码
        if response.encoding == 'ISO-8859-1':
            response.encoding = response.apparent_encoding
            
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 移除脚本、样式和其他不需要的元素
        for element in soup(["script", "style", "nav", "footer", "header", "aside", "form"]):
            element.extract()
        
        # 尝试找到主要内容区域
        main_content = None
        for tag in ['article', 'main', '.content', '#content', '.post', '.article', '.entry']:
            if tag.startswith('.') or tag.startswith('#'):
                main_content = soup.select_one(tag)
            else:
                main_content = soup.find(tag)
                
            if main_content:
                break
                
        # 如果找到主要内容区域，则使用它，否则使用整个页面
        if main_content:
            text = main_content.get_text()
        else:
            text = soup.get_text()
        
        # 清理文本
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = '\n'.join(chunk for chunk in chunks if chunk)
        
        # 限制文本长度，避免超出 API 限制
        return text[:15000]
    except Exception as e:
        print(f"提取文章内容时出错: {e}")
        print(f"错误类型: {type(e).__name__}")
        import traceback
        print(f"错误详情: {traceback.format_exc()}")
        return ""


def call_gemini(prompt):
    """调 Gemini，429/额度耗尽时自动换下一个模型；全部耗尽返回 None（调用方据此停跑，不再烧额度）。"""
    last_err = None
    for model_name in MODEL_PRIORITY:
        try:
            m = genai.GenerativeModel(model_name)
            return m.generate_content(prompt).text
        except Exception as e:
            last_err = e
            msg = str(e)
            if "429" in msg or "ResourceExhausted" in msg or "quota" in msg.lower():
                print(f"模型 {model_name} 额度耗尽，换下一个模型重试...")
                continue
            print(f"模型 {model_name} 调用出错: {e}")
            return None
    print(f"所有模型额度都耗尽了: {last_err}")
    return None


def generate_chinese_summary(title, content, url):
    """一次调用直接出中文标题+中文摘要（原来是摘要+翻标题+翻摘要=3 次调用）。返回 (中文标题, 中文摘要)，额度耗尽返回 None。"""
    if content:
        prompt = f"""
请阅读以下文章，直接用中文输出，不要输出英文。

标题：{title}

正文：
{content[:12000]}

要求：
1. 第一行输出格式：标题：<中文标题，不超过 30 字>
2. 第二行起输出格式：摘要：<中文摘要，不超过 300 字，抓住要点>
3. 只输出这两部分，不要解释、不要多余前缀。
"""
    else:
        prompt = f"""
请根据标题和链接总结这篇文章，直接用中文输出，不要输出英文。

标题：{title}
链接：{url}

要求：
1. 第一行输出格式：标题：<中文标题，不超过 30 字>
2. 第二行起输出格式：摘要：<中文摘要，不超过 300 字，抓住要点>
3. 如果无法访问链接，摘要写“无法访问文章链接。”，不要编造内容。
4. 只输出这两部分，不要解释、不要多余前缀。
"""
    text = call_gemini(prompt)
    if text is None:
        return None
    text = text.strip()
    m_title = re.search(r"标题[：:]\s*(.+)", text)
    m_sum = re.search(r"摘要[：:]\s*(.+)", text, re.DOTALL)
    chinese_title = m_title.group(1).strip() if m_title else title
    chinese_summary = m_sum.group(1).strip() if m_sum else text
    return chinese_title, chinese_summary


def create_markdown_file(stories_with_summaries):
    """创建 Markdown 文件"""
    today = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    
    md_content = f"""# Hacker News 热门文章摘要 ({today})

这是今日 [Hacker News](https://news.ycombinator.com/) 上最热门的文章摘要。

"""
    
    for i, story in enumerate(stories_with_summaries, 1):
        md_content += f"## {i}. {story['chinese_title']}\n\n"
        md_content += f"**原文标题**: {story['title']}\n\n"
        md_content += f"**原文链接**: [{story['url']}]({story['url']})\n\n"
        md_content += f"{story['chinese_summary']}\n\n"
        md_content += "---\n\n"
    
    # 创建输出目录
    os.makedirs('output', exist_ok=True)
    
    # 保存 Markdown 文件
    file_path = f"output/hacker_news_summary_{today}.md"
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    # 创建 index.md 文件作为 GitHub Pages 的主页
#     index_content = f"""# Hacker News 每日摘要

# ## 最新摘要 ({today})

# [查看今日摘要](hacker_news_summary_{today}.md)

# """
    
#     with open('output/index.md', 'w', encoding='utf-8') as f:
#         f.write(index_content)
    
#     print(f"Markdown 文件已保存到 {file_path}")
    return file_path


def write_head_contents(stories_with_summaries):
    """写入 README.md 文件的头部信息和当日 Top 10 摘要"""
    write_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    today = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    
    # 头部内容
    head_contents = inspect.cleandoc(f"""# Hacker News 每日摘要
    
这是 Top 10 的每日摘要，更多请点击 [Top 100](output/hacker_news_summary_{today}.md)

*最后自动更新时间: {write_time}*

""")
    
    # 添加当日 Top 10
    if stories_with_summaries:
        for i, story in enumerate(stories_with_summaries[:10], 1):
            head_contents += f"\n## {i}. {story['chinese_title']}\n\n"
            head_contents += f"**原文标题**: {story['title']}\n\n"
            head_contents += f"**原文链接**: [{story['url']}]({story['url']})\n\n"
            head_contents += f"{story['chinese_summary']}\n\n"
            head_contents += "---\n"
    
    # 添加历史记录
    head_contents += "\n## 历史记录\n\n"
    head_contents += "| 序号 | 文件 |\n"
    head_contents += "| --- | --- |\n"
    
    # 获取并排序历史文件
    history_files = []
    for file in os.listdir('output'):
        if file.startswith('hacker_news_summary_') and file.endswith('.md'):
            file_path = os.path.join('output', file)
            file_time = os.path.getmtime(file_path)
            date_str = file[20:-3]  # 从文件名提取日期
            history_files.append((file, date_str, file_time))
    
    # 按时间倒序排序
    history_files.sort(key=lambda x: x[2], reverse=True)
    
    # 添加历史记录表格
    for i, (file, date_str, _) in enumerate(history_files, 1):
        head_contents += f"| {i} | [{date_str}](output/{file}) |\n"
    
    # 写入文件
    write_text("README.md", 'w', head_contents)
    print("README.md 更新完成")

def main():
    print("开始运行 Hacker News 文章摘要提取器...")
    
    # 获取热门文章
    stories = fetch_top_stories(limit=100)
    print(f"成功获取 {len(stories)} 篇文章")
    if not stories:
        print("错误：没有抓到任何文章，不写文件、不覆盖 README，直接退出（返回非 0，让 Actions 显示失败）。")
        sys.exit(1)
    
    stories_with_summaries = []
    
    for i, story in enumerate(stories, 1):
        print(f"\n正在处理第 {i}/{len(stories)} 篇文章: {story['title']}")
        
        # 提取文章内容
        content = extract_article_content(story['url'])
        if content:
            print(f"成功提取文章内容，长度: {len(content)} 字符")
        else:
            print("无法提取文章内容，尝试按标题+链接直接生成摘要")

        # 一次调用直接出中文标题+中文摘要；额度耗尽返回 None，停跑并保留已完成的部分
        result = generate_chinese_summary(story['title'], content, story['url'])
        if result is None:
            print("今日免费额度已耗尽，停止继续调用，保留已完成的部分。")
            break
        chinese_title, chinese_summary = result
        time.sleep(4)  # Lite 模型 15 RPM，每次调用间隔 4 秒

        stories_with_summaries.append({
            **story,
            'summary': chinese_summary,
            'chinese_title': chinese_title,
            'chinese_summary': chinese_summary
        })
        
        # 保存进度
        with open('progress.json', 'w', encoding='utf-8') as f:
            json.dump(stories_with_summaries, f, ensure_ascii=False, indent=2)
        
        print(f"已完成第 {i} 篇文章的处理")
        time.sleep(2)
    
    if not stories_with_summaries:
        print("错误：没有产出任何摘要（可能是额度耗尽），不写文件、不覆盖 README，直接退出。")
        sys.exit(1)

    # 创建 Markdown 文件
    md_file = create_markdown_file(stories_with_summaries)
    
    # 更新 README.md
    write_head_contents(stories_with_summaries)
    
    print("处理完成！")

def write_text(file_name, method, text):
    """
    write text to file
    method: 'a'-append, 'w'-overwrite
    """
    with open(file_name, method, encoding='utf-8') as f:
        f.write(text)

if __name__ == "__main__":
    main()