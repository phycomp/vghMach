class PaymentHandler:
    def __init__(self, order):
        self.order = order
        self.fiat_gateway = StripeAdapter()
        self.ftc_gateway = FTCBlockchain()
    
    def process_payment(self, split):
        """ 处理法币与FTC混合支付 """
        # 拆分支付比例示例：{ 'fiat': 0.7, 'ftc': 0.3 }
        fiat_amount = self.order.total * split['fiat']
        ftc_amount = self.order.total * split['ftc']
        
        # 并行处理支付
        results = {
            'fiat': self.fiat_gateway.charge(fiat_amount),
            'ftc': self.ftc_gateway.transfer(ftc_amount)
        }
        
        # 原子性验证
        if all(results.values()):
            return generate_hybrid_receipt(results)
        else:
            self._rollback_payments(results)
            raise PaymentFailedError
