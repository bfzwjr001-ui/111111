import json
import os
from datetime import datetime

class DataManager:
    def __init__(self):
        self.history_file = 'data/history.json'
        self.history = self.load_history()
        
    def load_history(self):
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
        
    def save_history(self, content, is_abusive, confidence):
        record = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'content': content,
            'is_abusive': is_abusive,
            'confidence': confidence
        }
        self.history.append(record)
        
        # 确保data目录存在
        os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
        
        # 保存历史记录
        with open(self.history_file, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)
            
    def get_recent_history(self, limit=10):
        return self.history[-limit:] if self.history else []
        
    def export_history(self, filename):
        """导出历史记录到指定文件"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)