class ServicePricing:
    def __init__(self, service_type):
        self.base_price = self._load_base_price(service_type)
        self.dynamic_factors = {
            'demand_ratio': 0.3,   # 实时需求系数
            'provider_rating': 0.2,# 服务者信誉系数
            'urgency_level': 0.15, # 紧急程度
            'material_cost': 0.35  # 耗材成本(清洁剂/油费等)
        }
    
    def calculate_price(self, factors):
        """ 输入实时参数，输出动态价格 """
        adjustment = sum(
            factors[key] * self.dynamic_factors[key] 
            for key in self.dynamic_factors
        )
        return self.base_price * (1 + adjustment)

# 示例：紧急清洁服务定价
clean_service = ServicePricing('cleaning')
price = clean_service.calculate_price({
    'demand_ratio': 1.2,      # 当前需求上涨20%
    'provider_rating': 0.9,   # 服务者评分90/100
    'urgency_level': 0.5,     # 需2小时内完成
    'material_cost': 0.1      # 耗材成本增加10%
})  # 输出价格 = 基准价 * (1 + 1.2*0.3 + 0.9*0.2 + 0.5*0.15 + 0.1*0.35)
