# 清洁服务设备数据监控
class CleaningDeviceMonitor:
    def __init__(self, device_id):
        self.device = IOT.connect(device_id)
    
    def collect_metrics(self):
        return {
            'water_usage_l': self.device.get_sensor('water_flow'),
            'chemical_ml': self.device.get_sensor('detergent'),
            'pressure_bar': self.device.get_sensor('pressure'),
            'duration_min': self.device.get_usage_duration()
        }
    
    def generate_evidence(self):
        metrics = self.collect_metrics()
        return {
            'hash': hash_data(metrics),
            'signature': sign_data(metrics, PRIVATE_KEY)
        }
