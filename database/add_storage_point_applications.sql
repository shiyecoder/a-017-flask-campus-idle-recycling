CREATE TABLE IF NOT EXISTS storage_point_applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    point_name VARCHAR(100) NOT NULL COMMENT '暂存点名称',
    reason TEXT NOT NULL COMMENT '申请原因',
    applicant_id INT NOT NULL COMMENT '申请人ID',
    status VARCHAR(20) DEFAULT 'pending' COMMENT '审核状态:pending/approved/rejected',
    reviewer_id INT DEFAULT NULL COMMENT '审核人ID',
    review_remark VARCHAR(255) DEFAULT '' COMMENT '审核备注',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (applicant_id) REFERENCES users(id),
    FOREIGN KEY (reviewer_id) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='暂存点申请表';
