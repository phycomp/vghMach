@app.get("/credit/{merchant_id}")
async def get_credit_profile(merchant_id: str):
    # 从多数据源聚合信息
    base = get_pg_credit(merchant_id)
    logs = get_recent_events(merchant_id)
    ml_risk = ml_predictor.predict(merchant_id)
    
    return {
        "base_score": base.score,
        "ranking": f"前{base.percentile}%",
        "risk_indicators": [
            {"name": "异常交易模式", "score": ml_risk['transaction']},
            {"name": "服务波动性", "score": ml_risk['service']}
        ],
        "history": transform_event_logs(logs)
    }
