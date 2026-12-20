-- 商家基础信用分
CREATE TABLE merchant_credit (
    merchant_id UUID PRIMARY KEY,
    base_score NUMERIC(5,2) DEFAULT 100.00,
    last_updated TIMESTAMPTZ DEFAULT NOW(),
    FOREIGN KEY (merchant_id) REFERENCES merchants(id)
);

-- 信用事件日志
CREATE TABLE credit_events (
    event_id BIGSERIAL PRIMARY KEY,
    merchant_id UUID,
    event_type VARCHAR(50), -- 如'positive_review'/'late_delivery'
    impact_value NUMERIC(5,2), -- 分数变动值
    description TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    INDEX idx_merchant_events (merchant_id, created_at DESC)
);
