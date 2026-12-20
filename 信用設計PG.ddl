-- 服务类型元数据表
CREATE TABLE service_types (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL, -- 如 "清洁服务"
    base_price NUMERIC(10,2),
    mongo_collection VARCHAR(50) -- 关联的MongoDB集合名
);

-- 订单表
CREATE TABLE orders (
    order_id UUID PRIMARY KEY,
    user_id INT REFERENCES users(id),
    service_type_id INT REFERENCES service_types(id),
    mongo_doc_id VARCHAR(24), -- 关联的MongoDB文档ID
    total_price NUMERIC(10,2),
    status VARCHAR(20) CHECK (status IN ('pending','processing','completed'))
);
