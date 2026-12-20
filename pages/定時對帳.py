def reconcile_orders():
    # 查找状态不一致的订单
    pg_orders = db_pg.execute("""
        SELECT order_id FROM orders 
        WHERE status = 'pending' 
          AND created_at < NOW() - INTERVAL '1 hour'
    """)
    
    for order in pg_orders:
        mg_doc = db_mg.service_details.find_one({"order_ref": order.id})
        if not mg_doc:
            db_pg.execute("""
                UPDATE orders SET status = 'failed'
                WHERE order_id = %s
            """, (order.id,))
