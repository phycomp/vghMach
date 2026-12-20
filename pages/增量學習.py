from river import compose, preprocessing, anomaly

model = compose.Pipeline(
    preprocessing.StandardScaler(),
    anomaly.HalfSpaceTrees(
        n_trees=50,
        height=15,
        window_size=1000
    )
)

# 實時更新模型
for item in stream:
    features = extract_features(item)
    model.learn_one(features)
    if model.score_one(features) > 0.95:
        trigger_alert(item)
