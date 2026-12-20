from sklearn.ensemble import IsolationForest

class CreditAnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(n_estimators=100)
        
    def train(self, features):
        """ 输入特征矩阵包括：
            - 订单量波动率
            - 评价情感分析分数
            - 登录地理位置变化频率
        """
        self.model.fit(features)
    
    def predict_risk(self, merchant_data):
        score = self.model.decision_function(merchant_data)
        return 1 - (score + 0.5)  # 转换为0-1风险概率
