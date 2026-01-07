import pytest
from ml_content_moderator import ContentModerator
from data_manager import DataManager
import json
import os

@pytest.fixture
def moderator():
    return ContentModerator()

@pytest.fixture
def data_manager():
    return DataManager()

def test_moderator_initialization(moderator):
    """测试内容审核器初始化"""
    assert moderator.model is not None
    assert moderator.vectorizer is not None
    assert moderator.abuse_words is not None

def test_normal_text_prediction(moderator):
    """测试正常文本预测"""
    text = "这是一个正常的文本内容"
    is_abusive, confidence = moderator.predict(text)
    assert not is_abusive
    assert 0 <= confidence <= 1

def test_abusive_text_prediction(moderator):
    """测试违规文本预测"""
    text = "这是包含违禁词的内容"
    is_abusive, confidence = moderator.predict(text)
    assert is_abusive
    assert 0 <= confidence <= 1

def test_data_manager_initialization(data_manager):
    """测试数据管理器初始化"""
    assert data_manager.history_file is not None
    assert isinstance(data_manager.history, list)

def test_save_and_load_history(data_manager):
    """测试历史记录的保存和加载"""
    content = "测试内容"
    is_abusive = True
    confidence = 0.95
    
    # 保存历史记录
    data_manager.save_history(content, is_abusive, confidence)
    
    # 获取最近记录
    recent = data_manager.get_recent_history(1)
    assert len(recent) == 1
    assert recent[0]['content'] == content
    assert recent[0]['is_abusive'] == is_abusive
    assert recent[0]['confidence'] == confidence

def test_config_loading():
    """测试配置文件加载"""
    with open('config.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    assert 'model_path' in config
    assert 'settings' in config
    assert 'gui' in config

def test_required_files_exist():
    """测试必要文件是否存在"""
    required_files = [
        'config.json',
        'models/svm_tfidf_model.pkl',
        'models/tfidf_vectorizer.pkl',
        'data/abuse_words.txt'
    ]
    
    for file_path in required_files:
        assert os.path.exists(file_path), f"Required file {file_path} does not exist"