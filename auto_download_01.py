import requests
from bs4 import BeautifulSoup
import os
import urllib.parse

def download_files(base_url):
    # 建立session以重複使用連接
    session = requests.Session()
    
    try:
        # 獲取網頁內容
        response = session.get(base_url)
        response.raise_for_status()
        
        # 解析HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 找出所有連結
        links = soup.find_all('a')
        
        # 遍歷所有連結
        for link in links:
            href = link.get('href')
            if href and (href.startswith('data/') or href.startswith('code/')):
                # 構建完整URL
                file_url = urllib.parse.urljoin(base_url, href)
                
                # 建立本地目錄
                local_path = href
                os.makedirs(os.path.dirname(local_path), exist_ok=True)
                
                try:
                    # 下載檔案
                    print(f"正在下載: {file_url}")
                    file_response = session.get(file_url)
                    file_response.raise_for_status()
                    
                    # 保存檔案
                    with open(local_path, 'wb') as f:
                        f.write(file_response.content)
                    print(f"成功下載: {local_path}")
                    
                except Exception as e:
                    print(f"下載 {file_url} 時發生錯誤: {str(e)}")
                    
    except Exception as e:
        print(f"獲取網頁內容時發生錯誤: {str(e)}")

# 執行下載
if __name__ == "main":
    base_url = 'https://gnosis.cx/better/'
    print("開始下載檔案...")
    download_files(base_url)
    print("下載完成!")
