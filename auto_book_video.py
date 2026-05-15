#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
读书短视频自动生成器 - 主脚本
Book Video Creator - Main Automation Script

功能：豆瓣/当当书籍爬虫 + 视频生成工作流
"""

import os
import sys
import json
import time
import logging
import argparse
import requests
import yaml
from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path
from bs4 import BeautifulSoup
import re

# ==================== 配置区 ====================
BASE_DIR = Path(__file__).parent
CONFIG_PATH = BASE_DIR / "CONFIG_TEMPLATE.yaml"
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"

# 确保目录存在
for directory in [DATA_DIR, LOG_DIR, DATA_DIR / "books", DATA_DIR / "scripts", DATA_DIR / "storyboards"]:
    directory.mkdir(parents=True, exist_ok=True)

# 日志配置
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_DIR / f"book_video_{datetime.now().strftime('%Y%m%d')}.log", encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


# ==================== 配置加载 ====================
def load_config(config_path: str = None) -> Dict:
    """加载配置文件"""
    config_file = Path(config_path) if config_path else CONFIG_PATH
    with open(config_file, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


# ==================== 豆瓣书籍爬虫 ====================
class DoubanBookCrawler:
    """豆瓣书籍TOP250爬虫"""
    
    BASE_URL = "https://book.douban.com/top250"
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8'
    }
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)
    
    def get_top250(self, start: int = 0) -> List[Dict]:
        """获取豆瓣TOP250一页数据"""
        try:
            response = self.session.get(f"{self.BASE_URL}?start={start}")
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            books = []
            items = soup.find_all('tr', class_='item')
            
            for item in items:
                book = self._parse_book_item(item)
                if book:
                    books.append(book)
                    logger.info(f"爬取书籍: {book['title']}")
            
            return books
        except Exception as e:
            logger.error(f"豆瓣TOP250爬取失败 (start={start}): {e}")
            return []
    
    def _parse_book_item(self, item) -> Optional[Dict]:
        """解析单条书籍信息"""
        try:
            # 封面和链接
            cover_div = item.find('td', width='100')
            cover_url = cover_div.find('img')['src'] if cover_div and cover_div.find('img') else ''
            detail_url = cover_div.find('a')['href'] if cover_div and cover_div.find('a') else ''
            
            # 书名和信息
            title_div = item.find('div', class_='pl2')
            title = title_div.find('a').get_text(strip=True).replace('\n', '').replace(' ', '') if title_div and title_div.find('a') else ''
            
            # 作者/出版社等信息
            info_span = item.find('p', class_='pl')
            info_text = info_span.get_text(strip=True) if info_span else ''
            
            # 评分和评价人数
            rating_span = item.find('span', class_='rating_nums')
            rating = float(rating_span.get_text(strip=True)) if rating_span else 0.0
            
            people_span = item.find('span', class_='pl')
            people_text = people_span.get_text(strip=True) if people_span else ''
            people_match = re.search(r'(\d+)人评价', people_text)
            people_count = int(people_match.group(1)) if people_match else 0
            
            # 简介
            quote_span = item.find('span', class_='inq')
            quote = quote_span.get_text(strip=True) if quote_span else ''
            
            # 解析作者和出版社
            author, publisher, publish_year, price = self._parse_info_text(info_text)
            
            return {
                'title': title,
                'author': author,
                'publisher': publisher,
                'publish_year': publish_year,
                'price': price,
                'rating': rating,
                'people_count': people_count,
                'cover_url': cover_url,
                'detail_url': detail_url,
                'quote': quote,
                'source': 'douban_top250',
                'crawl_time': datetime.now().isoformat()
            }
        except Exception as e:
            logger.warning(f"解析书籍项失败: {e}")
            return None
    
    def _parse_info_text(self, info_text: str) -> tuple:
        """解析作者、出版社等信息"""
        parts = info_text.split('/')
        author = '/'.join(parts[:-3]).strip() if len(parts) > 3 else parts[0].strip() if parts else ''
        publisher = parts[-3].strip() if len(parts) >= 3 else ''
        publish_year = parts[-2].strip() if len(parts) >= 2 else ''
        price = parts[-1].strip() if parts else ''
        return author, publisher, publish_year, price
    
    def get_book_detail(self, detail_url: str) -> Dict:
        """获取书籍详细信息"""
        try:
            response = self.session.get(detail_url)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 内容简介
            intro_div = soup.find('div', class_='intro')
            description = intro_div.get_text(strip=True) if intro_div else ''
            
            # ISBN
            info_div = soup.find('div', id='info')
            isbn = ''
            if info_div:
                info_text = info_div.get_text()
                isbn_match = re.search(r'ISBN:\s*(\d+)', info_text)
                isbn = isbn_match.group(1) if isbn_match else ''
            
            return {
                'description': description,
                'isbn': isbn
            }
        except Exception as e:
            logger.error(f"获取书籍详情失败: {e}")
            return {}
    
    def crawl_all_top250(self) -> List[Dict]:
        """爬取完整TOP250"""
        all_books = []
        for start in range(0, 250, 25):
            logger.info(f"正在爬取豆瓣TOP250第 {start//25 + 1} 页...")
            books = self.get_top250(start)
            all_books.extend(books)
            time.sleep(2)  # 防反爬
        
        # 保存数据
        output_file = DATA_DIR / "douban_top250.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_books, f, ensure_ascii=False, indent=2)
        
        logger.info(f"豆瓣TOP250爬取完成，共 {len(all_books)} 本，已保存到 {output_file}")
        return all_books


# ==================== 当当网爬虫 ====================
class DangdangCrawler:
    """当当网畅销榜爬虫"""
    
    BASE_URL = "http://bang.dangdang.com/books/bestsellers"
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept-Language': 'zh-CN,zh;q=0.9'
    }
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)
    
    def get_bestsellers(self, page: int = 1) -> List[Dict]:
        """获取畅销榜数据"""
        try:
            url = f"{self.BASE_URL}/01.00.00.00.00.00-24hours-0-0-1-{page}"
            response = self.session.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            
            books = []
            items = soup.find_all('li', class_='')
            
            for i, item in enumerate(items[5:25], 1):  # 跳过一些无关元素
                try:
                    book = self._parse_item(item, i)
                    if book:
                        books.append(book)
                except Exception as e:
                    logger.warning(f"解析第{i}项失败: {e}")
            
            return books
        except Exception as e:
            logger.error(f"当当畅销榜爬取失败: {e}")
            return []
    
    def _parse_item(self, item, rank: int) -> Optional[Dict]:
        """解析单条记录"""
        try:
            title_elem = item.find('div', class_='name')
            if not title_elem:
                return None
            
            title = title_elem.get_text(strip=True)
            detail_url = title_elem.find('a')['href'] if title_elem.find('a') else ''
            
            author_elem = item.find('div', class_='publisher_info')
            author = author_elem.get_text(strip=True) if author_elem else ''
            
            price_elem = item.find('span', class_='price_n')
            price = price_elem.get_text(strip=True) if price_elem else ''
            
            cover_elem = item.find('img')
            cover_url = cover_elem['src'] if cover_elem else ''
            
            return {
                'rank': rank,
                'title': title,
                'author': author,
                'price': price,
                'cover_url': cover_url,
                'detail_url': detail_url,
                'source': 'dangdang_bestseller',
                'crawl_time': datetime.now().isoformat()
            }
        except Exception:
            return None
    
    def crawl_bestsellers(self, pages: int = 5) -> List[Dict]:
        """爬取多页畅销榜"""
        all_books = []
        for page in range(1, pages + 1):
            logger.info(f"正在爬取当当畅销榜第 {page} 页...")
            books = self.get_bestsellers(page)
            all_books.extend(books)
            time.sleep(1.5)
        
        output_file = DATA_DIR / "dangdang_bestsellers.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_books, f, ensure_ascii=False, indent=2)
        
        logger.info(f"当当畅销榜爬取完成，共 {len(all_books)} 本，已保存到 {output_file}")
        return all_books


# ==================== 书籍信息存储 ====================
class BookDataManager:
    """书籍数据管理器"""
    
    def __init__(self):
        self.books_dir = DATA_DIR / "books"
        self.books_dir.mkdir(exist_ok=True)
    
    def save_book(self, book_data: Dict) -> str:
        """保存单本书籍信息"""
        book_id = self._generate_book_id(book_data['title'])
        file_path = self.books_dir / f"{book_id}.json"
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(book_data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"书籍信息已保存: {file_path}")
        return str(file_path)
    
    def _generate_book_id(self, title: str) -> str:
        """生成书籍ID"""
        import hashlib
        return hashlib.md5(title.encode('utf-8')).hexdigest()[:8]
    
    def load_book(self, book_id: str) -> Optional[Dict]:
        """加载书籍信息"""
        file_path = self.books_dir / f"{book_id}.json"
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None
    
    def list_books(self) -> List[str]:
        """列出所有已保存的书籍"""
        return [f.stem for f in self.books_dir.glob("*.json")]


# ==================== Pixelle-Video API封装 ====================
class PixelleVideoClient:
    """Pixelle-Video API客户端"""
    
    def __init__(self, config: Dict):
        self.base_url = config['pixelle']['base_url']
        self.default_template = config['pixelle']['default_template']
        self.video_duration = config['pixelle']['video_duration']
        self.session = requests.Session()
    
    def generate_video(self, prompt: str, **kwargs) -> Optional[str]:
        """生成单个视频"""
        try:
            payload = {
                'prompt': prompt,
                'template': kwargs.get('template', self.default_template),
                'duration': kwargs.get('duration', self.video_duration),
                'aspect_ratio': kwargs.get('aspect_ratio', '9:16'),
                'negative_prompt': kwargs.get('negative_prompt', '')
            }
            
            logger.info(f"正在生成视频: {prompt[:50]}...")
            response = self.session.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=600
            )
            response.raise_for_status()
            
            result = response.json()
            task_id = result.get('task_id')
            
            # 轮询任务状态
            video_url = self._wait_for_completion(task_id)
            if video_url:
                logger.info(f"视频生成成功: {task_id}")
                return video_url
            
        except Exception as e:
            logger.error(f"视频生成失败: {e}")
        return None
    
    def _wait_for_completion(self, task_id: str, max_wait: int = 600) -> Optional[str]:
        """等待任务完成"""
        start_time = time.time()
        while time.time() - start_time < max_wait:
            try:
                response = self.session.get(f"{self.base_url}/api/status/{task_id}")
                result = response.json()
                
                status = result.get('status')
                if status == 'completed':
                    return result.get('video_url')
                elif status == 'failed':
                    logger.error(f"任务失败: {result.get('error')}")
                    return None
                
                time.sleep(10)
            except Exception as e:
                logger.warning(f"检查状态失败: {e}")
                time.sleep(5)
        
        logger.error("任务超时")
        return None


# ==================== 任务队列管理器 ====================
class TaskQueue:
    """批量任务队列管理"""
    
    def __init__(self):
        self.queue_file = DATA_DIR / "task_queue.json"
        self._init_queue()
    
    def _init_queue(self):
        """初始化队列文件"""
        if not self.queue_file.exists():
            with open(self.queue_file, 'w', encoding='utf-8') as f:
                json.dump({'pending': [], 'processing': [], 'completed': [], 'failed': []}, f)
    
    def add_task(self, book_title: str, priority: int = 5) -> bool:
        """添加任务"""
        with open(self.queue_file, 'r+', encoding='utf-8') as f:
            queue = json.load(f)
            if book_title not in [t['title'] for t in queue['pending']]:
                queue['pending'].append({
                    'title': book_title,
                    'priority': priority,
                    'added_at': datetime.now().isoformat()
                })
                # 按优先级排序
                queue['pending'].sort(key=lambda x: -x['priority'])
                f.seek(0)
                json.dump(queue, f, ensure_ascii=False, indent=2)
                f.truncate()
                logger.info(f"任务已添加: {book_title}")
                return True
        return False
    
    def get_next_task(self) -> Optional[Dict]:
        """获取下一个待处理任务"""
        with open(self.queue_file, 'r+', encoding='utf-8') as f:
            queue = json.load(f)
            if queue['pending']:
                task = queue['pending'].pop(0)
                task['started_at'] = datetime.now().isoformat()
                queue['processing'].append(task)
                f.seek(0)
                json.dump(queue, f, ensure_ascii=False, indent=2)
                f.truncate()
                return task
        return None
    
    def mark_completed(self, task_title: str, result: Dict = None):
        """标记任务完成"""
        self._move_task(task_title, 'processing', 'completed', result)
    
    def mark_failed(self, task_title: str, error: str = ''):
        """标记任务失败"""
        self._move_task(task_title, 'processing', 'failed', {'error': error})
    
    def _move_task(self, task_title: str, from_list: str, to_list: str, extra: Dict = None):
        """移动任务状态"""
        with open(self.queue_file, 'r+', encoding='utf-8') as f:
            queue = json.load(f)
            for i, task in enumerate(queue[from_list]):
                if task['title'] == task_title:
                    task = queue[from_list].pop(i)
                    if extra:
                        task.update(extra)
                    task['finished_at'] = datetime.now().isoformat()
                    queue[to_list].append(task)
                    f.seek(0)
                    json.dump(queue, f, ensure_ascii=False, indent=2)
                    f.truncate()
                    break


# ==================== 主工作流 ====================
class BookVideoWorkflow:
    """读书视频生成主工作流"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.data_manager = BookDataManager()
        self.task_queue = TaskQueue()
        self.pixelle_client = PixelleVideoClient(config)
    
    def run_crawlers(self):
        """执行爬虫"""
        if self.config['book_source'].get('douban_top250'):
            logger.info("开始爬取豆瓣TOP250...")
            crawler = DoubanBookCrawler()
            books = crawler.crawl_all_top250()
            for book in books[:self.config['output'].get('batch_size', 5)]:
                self.data_manager.save_book(book)
                self.task_queue.add_task(book['title'])
        
        if self.config['book_source'].get('dangdang_bestseller'):
            logger.info("开始爬取当当畅销榜...")
            crawler = DangdangCrawler()
            books = crawler.crawl_bestsellers(pages=3)
            for book in books[:self.config['output'].get('batch_size', 5)]:
                self.data_manager.save_book(book)
                self.task_queue.add_task(book['title'])
    
    def process_next_task(self) -> bool:
        """处理下一个任务"""
        task = self.task_queue.get_next_task()
        if not task:
            logger.info("没有待处理的任务")
            return False
        
        book_title = task['title']
        logger.info(f"开始处理任务: {book_title}")
        
        try:
            # TODO: 这里集成文案生成、分镜规划、视频生成
            # 目前为框架完整，后续可扩展每个步骤
            
            # 模拟处理
            time.sleep(2)
            
            self.task_queue.mark_completed(book_title, {'video_path': f'./output/{book_title}.mp4'})
            logger.info(f"任务完成: {book_title}")
            return True
            
        except Exception as e:
            logger.error(f"任务处理失败 {book_title}: {e}")
            self.task_queue.mark_failed(book_title, str(e))
            return False
    
    def run_batch(self, count: int = None):
        """批量处理任务"""
        batch_size = count or self.config['output'].get('batch_size', 5)
        processed = 0
        
        while processed < batch_size:
            if self.process_next_task():
                processed += 1
            else:
                break
        
        logger.info(f"批量处理完成，共处理 {processed} 个任务")


# ==================== 命令行入口 ====================
def main():
    parser = argparse.ArgumentParser(description='读书短视频自动生成器')
    parser.add_argument('--crawl', action='store_true', help='执行爬虫')
    parser.add_argument('--daily', action='store_true', help='每日自动模式')
    parser.add_argument('--batch', type=int, help='批量处理数量')
    parser.add_argument('--book', type=str, help='生成指定书籍视频')
    parser.add_argument('--list', type=str, help='从书单文件生成')
    parser.add_argument('--config', type=str, help='配置文件路径')
    
    args = parser.parse_args()
    
    # 加载配置
    config = load_config(args.config)
    
    # 创建工作流实例
    workflow = BookVideoWorkflow(config)
    
    if args.crawl:
        workflow.run_crawlers()
    
    elif args.daily:
        logger.info("启动每日自动模式...")
        workflow.run_crawlers()
        workflow.run_batch()
    
    elif args.batch:
        workflow.run_batch(args.batch)
    
    elif args.book:
        workflow.task_queue.add_task(args.book)
        workflow.run_batch(1)
    
    elif args.list:
        with open(args.list, 'r', encoding='utf-8') as f:
            for line in f:
                book_title = line.strip()
                if book_title:
                    workflow.task_queue.add_task(book_title)
        workflow.run_batch()
    
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
