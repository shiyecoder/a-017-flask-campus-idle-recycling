ALTER TABLE trades
ADD COLUMN delivery_mode VARCHAR(20) DEFAULT 'direct' COMMENT '交易方式:direct协商面交/storage_point暂存点' AFTER status,
ADD COLUMN storage_point VARCHAR(100) DEFAULT '' COMMENT '暂存点名称' AFTER delivery_mode;
