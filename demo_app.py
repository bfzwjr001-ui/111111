import tkinter as tk
from tkinter import ttk, scrolledtext
from ml_content_moderator import ContentModerator
from data_manager import DataManager
import json

class ContentModeratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("内容审核智能体")
        self.root.geometry("800x600")
        
        # 加载配置
        with open('config.json', 'r', encoding='utf-8') as f:
            self.config = json.load(f)
            
        # 初始化模块
        self.moderator = ContentModerator()
        self.data_manager = DataManager()
        
        # 创建界面
        self.create_widgets()
        
    def create_widgets(self):
        # 创建输入框
        self.input_frame = ttk.LabelFrame(self.root, text="输入内容")
        self.input_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.input_text = scrolledtext.ScrolledText(self.input_frame, height=5)
        self.input_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 创建按钮框架
        self.button_frame = ttk.Frame(self.root)
        self.button_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.check_button = ttk.Button(self.button_frame, text="审核内容", command=self.check_content)
        self.check_button.pack(side=tk.LEFT, padx=5)
        
        self.clear_button = ttk.Button(self.button_frame, text="清空", command=self.clear_content)
        self.clear_button.pack(side=tk.LEFT, padx=5)
        
        # 创建结果显示框
        self.result_frame = ttk.LabelFrame(self.root, text="审核结果")
        self.result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.result_text = scrolledtext.ScrolledText(self.result_frame, height=10)
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
    def check_content(self):
        content = self.input_text.get("1.0", tk.END).strip()
        if not content:
            self.result_text.insert(tk.END, "请输入要审核的内容\n")
            return
            
        # 使用内容审核模块进行分析
        is_abusive, confidence = self.moderator.predict(content)
        
        # 显示结果
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, f"审核结果：\n")
        self.result_text.insert(tk.END, f"是否违规：{'是' if is_abusive else '否'}\n")
        self.result_text.insert(tk.END, f"置信度：{confidence:.2%}\n")
        
        # 保存到历史记录
        self.data_manager.save_history(content, is_abusive, confidence)
        
    def clear_content(self):
        self.input_text.delete("1.0", tk.END)
        self.result_text.delete("1.0", tk.END)

def main():
    root = tk.Tk()
    app = ContentModeratorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()