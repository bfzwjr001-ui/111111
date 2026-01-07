import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
import re
import os

class ContentModerator:
    def __init__(self):
        # 加载模型和向量化器
        self.model = joblib.load('models/svm_tfidf_model.pkl')
        self.vectorizer = joblib.load('models/tfidf_vectorizer.pkl')
        
        # 加载敏感词词典
        with open('data/abuse_words.txt', 'r', encoding='utf-8') as f:
            self.abuse_words = set(line.strip() for line in f)

    def predict(self, text):
        # 文本预处理
        text = self.preprocess_text(text)
        
        # 基于敏感词的快速判断
        text_words = set(text.lower().split())
        if self.abuse_words.intersection(text_words):
            return True, 0.95  # 如果包含敏感词，直接返回高置信度
            
        # ML模型预测
        text_vectorized = self.vectorizer.transform([text])
        prediction = self.model.predict(text_vectorized)[0]
        probability = self.model.predict_proba(text_vectorized)[0]
        confidence = max(probability)
        
        return bool(prediction), confidence
        
    def preprocess_text(self, text):
        # 转换为小写
        text = text.lower()
        # 移除特殊字符
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        # 移除多余空格
        text = ' '.join(text.split())
        return text