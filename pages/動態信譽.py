class ReputationEngine:
    BASE_SCORE = 1000
    
    def update(self, user_id, event_type, data):
        current = get_score(user_id)
        new_score = current + self._calc_delta(event_type, data)
        update_score(user_id, new_score)
    
    def _calc_delta(self, event_type, data):
        rules = {
            'service_completed': lambda d: 10 * d.get('rating', 1),
            'payment_dispute': lambda d: -50 if d['ruling_against'] else +20,
            'on_time_rate': lambda d: 0.5 * d['percentage'],
            'certification_added': lambda d: 30 * len(d['certs']),
            'equipment_verified': lambda d: 15 * d['device_count']
        }
        return rules[event_type](data)
