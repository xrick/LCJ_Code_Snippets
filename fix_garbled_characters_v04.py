import pandas as pd

# --- 請設定這裡 ---
input_filename = 'all_nbinfo_v3_editing.csv'  # 確認這是您的原始檔案名稱
output_filename = 'all_nbinfo_v4.csv'
# ------------------

# 我們要嘗試的編碼列表
encodings_to_try = ['utf-8', 'utf-8-sig', 'big5', 'gb18030', 'gbk', 'latin1']

df = None
correct_encoding = None

# 逐一嘗試列表中的編碼
for encoding in encodings_to_try:
    try:
        print(f"正在嘗試以 '{encoding}' 編碼讀取檔案...")
        # 嘗試讀取檔案
        df = pd.read_csv(input_filename, encoding=encoding, on_bad_lines='warn')
        print(f"成功！找到正確的編碼: '{encoding}'")
        correct_encoding = encoding
        break  # 找到可用的編碼後就跳出迴圈
    except UnicodeDecodeError:
        print(f"'{encoding}' 編碼失敗，繼續嘗試下一個...")
    except FileNotFoundError:
        print(f"錯誤：找不到檔案 '{input_filename}'。請確認檔案名稱是否正確，且與此程式碼放在同一個資料夾中。")
        break
    except Exception as e:
        print(f"讀取時發生未預期的錯誤: {e}")
        continue

# 如果成功讀取了檔案
if df is not None:
    try:
        # 將 DataFrame 存為 UTF-8 編碼的 CSV 檔案
        df.to_csv(output_filename, index=False, encoding='utf-8-sig') # 使用 utf-8-sig 確保 Excel 相容性
        print(f"\n轉換完成！檔案已成功另存為: '{output_filename}' (UTF-8 編碼)")
    except Exception as e:
        print(f"\n儲存檔案時發生錯誤: {e}")
elif correct_encoding is None:
    print("\n轉換失敗。嘗試了所有指定的編碼，但都無法成功讀取檔案。檔案可能已損毀，或使用了非常見的編碼。")