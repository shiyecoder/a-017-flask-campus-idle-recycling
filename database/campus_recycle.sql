-- =============================================
-- 基于Python的校园闲置资源回收系统 数据库脚本
-- =============================================

CREATE DATABASE IF NOT EXISTS campus_recycle DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE campus_recycle;

-- =============================================
-- 用户表
-- =============================================
DROP TABLE IF EXISTS announcements;
DROP TABLE IF EXISTS trades;
DROP TABLE IF EXISTS messages;
DROP TABLE IF EXISTS favorites;
DROP TABLE IF EXISTS item_images;
DROP TABLE IF EXISTS items;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
    password VARCHAR(64) NOT NULL COMMENT '密码(MD5)',
    real_name VARCHAR(50) DEFAULT '' COMMENT '真实姓名',
    phone VARCHAR(20) DEFAULT '' COMMENT '手机号',
    email VARCHAR(100) DEFAULT '' COMMENT '邮箱',
    student_id VARCHAR(20) DEFAULT '' COMMENT '学号',
    dormitory VARCHAR(100) DEFAULT '' COMMENT '宿舍地址',
    avatar VARCHAR(255) DEFAULT '' COMMENT '头像路径',
    role ENUM('user','admin') DEFAULT 'user' COMMENT '角色',
    status TINYINT DEFAULT 1 COMMENT '状态:1启用0禁用',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- =============================================
-- 物品分类表
-- =============================================
CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL COMMENT '分类名称',
    icon VARCHAR(50) DEFAULT '' COMMENT '图标',
    sort_order INT DEFAULT 0 COMMENT '排序',
    status TINYINT DEFAULT 1 COMMENT '状态:1启用0禁用',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='物品分类表';

-- =============================================
-- 闲置物品表
-- =============================================
CREATE TABLE items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL COMMENT '发布者ID',
    category_id INT NOT NULL COMMENT '分类ID',
    title VARCHAR(100) NOT NULL COMMENT '物品标题',
    description TEXT COMMENT '物品描述',
    item_condition VARCHAR(20) DEFAULT '轻微使用' COMMENT '新旧程度',
    price DECIMAL(10,2) NOT NULL COMMENT '售价',
    original_price DECIMAL(10,2) DEFAULT 0 COMMENT '原价',
    trade_method VARCHAR(20) DEFAULT '面交' COMMENT '交易方式',
    location VARCHAR(200) DEFAULT '' COMMENT '交易地点',
    status VARCHAR(20) DEFAULT 'pending' COMMENT '状态:pending/approved/rejected/sold/off_shelf',
    reject_reason VARCHAR(255) DEFAULT '' COMMENT '拒绝原因',
    view_count INT DEFAULT 0 COMMENT '浏览次数',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='闲置物品表';

-- =============================================
-- 物品图片表
-- =============================================
CREATE TABLE item_images (
    id INT AUTO_INCREMENT PRIMARY KEY,
    item_id INT NOT NULL COMMENT '物品ID',
    image_url VARCHAR(255) NOT NULL COMMENT '图片路径',
    sort_order INT DEFAULT 0 COMMENT '排序',
    FOREIGN KEY (item_id) REFERENCES items(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='物品图片表';

-- =============================================
-- 收藏表
-- =============================================
CREATE TABLE favorites (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL COMMENT '用户ID',
    item_id INT NOT NULL COMMENT '物品ID',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '收藏时间',
    UNIQUE KEY uk_user_item (user_id, item_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (item_id) REFERENCES items(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='收藏表';

-- =============================================
-- 留言消息表
-- =============================================
CREATE TABLE messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    item_id INT DEFAULT NULL COMMENT '相关物品ID',
    from_user_id INT NOT NULL COMMENT '发送者ID',
    to_user_id INT NOT NULL COMMENT '接收者ID',
    content TEXT NOT NULL COMMENT '消息内容',
    is_read TINYINT DEFAULT 0 COMMENT '是否已读:0未读1已读',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '发送时间',
    FOREIGN KEY (from_user_id) REFERENCES users(id),
    FOREIGN KEY (to_user_id) REFERENCES users(id),
    FOREIGN KEY (item_id) REFERENCES items(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='留言消息表';

-- =============================================
-- 交易记录表
-- =============================================
CREATE TABLE trades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    item_id INT NOT NULL COMMENT '物品ID',
    buyer_id INT NOT NULL COMMENT '买家ID',
    seller_id INT NOT NULL COMMENT '卖家ID',
    status VARCHAR(20) DEFAULT 'pending' COMMENT '状态:pending/accepted/completed/cancelled',
    remark TEXT COMMENT '备注',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (item_id) REFERENCES items(id),
    FOREIGN KEY (buyer_id) REFERENCES users(id),
    FOREIGN KEY (seller_id) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='交易记录表';

-- =============================================
-- 公告表
-- =============================================
CREATE TABLE announcements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    admin_id INT NOT NULL COMMENT '发布管理员ID',
    title VARCHAR(200) NOT NULL COMMENT '公告标题',
    content TEXT NOT NULL COMMENT '公告内容',
    status TINYINT DEFAULT 1 COMMENT '状态:1发布0草稿',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (admin_id) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='公告表';

-- =============================================
-- 测试数据
-- =============================================

-- 用户数据 (密码均为123456, MD5: e10adc3949ba59abbe56e057f20f883e)
-- 管理员密码: admin123, MD5: 0192023a7bbd73250516f069df18b500
INSERT INTO users (username, password, real_name, phone, email, student_id, dormitory, avatar, role, status, create_time) VALUES
('admin', '0192023a7bbd73250516f069df18b500', '系统管理员', '13800000000', 'admin@campus.edu.cn', 'ADMIN001', '行政楼201', '', 'admin', 1, '2025-09-01 08:00:00'),
('zhangsan', 'e10adc3949ba59abbe56e057f20f883e', '张三', '13811111111', 'zhangsan@stu.edu.cn', '2022010101', '东区1号楼301', '', 'user', 1, '2025-09-05 10:20:00'),
('lisi', 'e10adc3949ba59abbe56e057f20f883e', '李四', '13822222222', 'lisi@stu.edu.cn', '2022010102', '东区1号楼302', '', 'user', 1, '2025-09-06 14:30:00'),
('wangwu', 'e10adc3949ba59abbe56e057f20f883e', '王五', '13833333333', 'wangwu@stu.edu.cn', '2022020201', '西区3号楼105', '', 'user', 1, '2025-09-10 09:15:00'),
('zhaoliu', 'e10adc3949ba59abbe56e057f20f883e', '赵六', '13844444444', 'zhaoliu@stu.edu.cn', '2022020202', '西区3号楼106', '', 'user', 1, '2025-09-12 16:45:00'),
('sunqi', 'e10adc3949ba59abbe56e057f20f883e', '孙七', '13855555555', 'sunqi@stu.edu.cn', '2023010101', '南区2号楼408', '', 'user', 1, '2025-10-01 11:00:00'),
('zhouba', 'e10adc3949ba59abbe56e057f20f883e', '周八', '13866666666', 'zhouba@stu.edu.cn', '2023010102', '南区2号楼409', '', 'user', 1, '2025-10-05 13:20:00'),
('wujiu', 'e10adc3949ba59abbe56e057f20f883e', '吴九', '13877777777', 'wujiu@stu.edu.cn', '2023020201', '北区1号楼210', '', 'user', 1, '2025-10-10 08:40:00'),
('zhengshi', 'e10adc3949ba59abbe56e057f20f883e', '郑十', '13888888888', 'zhengshi@stu.edu.cn', '2023020202', '北区1号楼211', '', 'user', 1, '2025-10-15 15:30:00'),
('chenxiao', 'e10adc3949ba59abbe56e057f20f883e', '陈晓', '13899999999', 'chenxiao@stu.edu.cn', '2021010101', '东区2号楼501', '', 'user', 1, '2025-10-20 10:10:00'),
('liuyan', 'e10adc3949ba59abbe56e057f20f883e', '刘燕', '13800001111', 'liuyan@stu.edu.cn', '2021010102', '东区2号楼502', '', 'user', 1, '2025-11-01 09:00:00'),
('huanghe', 'e10adc3949ba59abbe56e057f20f883e', '黄河', '13800002222', 'huanghe@stu.edu.cn', '2024010101', '西区1号楼101', '', 'user', 1, '2025-11-05 14:00:00'),
('linmei', 'e10adc3949ba59abbe56e057f20f883e', '林美', '13800003333', 'linmei@stu.edu.cn', '2024010102', '西区1号楼102', '', 'user', 1, '2025-11-10 11:30:00'),
('yangguang', 'e10adc3949ba59abbe56e057f20f883e', '杨光', '13800004444', 'yangguang@stu.edu.cn', '2024020201', '南区1号楼303', '', 'user', 1, '2025-11-15 16:20:00'),
('hejing', 'e10adc3949ba59abbe56e057f20f883e', '何静', '13800005555', 'hejing@stu.edu.cn', '2024020202', '南区1号楼304', '', 'user', 1, '2025-11-20 12:45:00'),
('xuzhi', 'e10adc3949ba59abbe56e057f20f883e', '徐志', '13800006666', 'xuzhi@stu.edu.cn', '2022030301', '北区2号楼110', '', 'user', 0, '2025-12-01 08:30:00');

-- 分类数据
INSERT INTO categories (name, icon, sort_order, status) VALUES
('书籍教材', 'Reading', 1, 1),
('电子产品', 'Monitor', 2, 1),
('生活用品', 'Coffee', 3, 1),
('服装鞋帽', 'Shirt', 4, 1),
('运动器材', 'Football', 5, 1),
('文具办公', 'Edit', 6, 1),
('其他', 'More', 7, 1);

-- 物品数据
INSERT INTO items (user_id, category_id, title, description, item_condition, price, original_price, trade_method, location, status, view_count, create_time) VALUES
(2, 1, '高等数学同济第七版上下册', '考完研了用不到了，内附详细笔记，重点章节都有标注，适合考研复习使用', '轻微使用', 25.00, 89.00, '面交', '东区图书馆门口', 'approved', 156, '2025-12-01 10:00:00'),
(2, 2, 'iPad Air 5 64G WiFi版', '2023年购入，贴了类纸膜，无磕碰无划痕，配有Apple Pencil二代和磁吸键盘壳', '几乎全新', 2800.00, 4799.00, '面交', '东区食堂', 'approved', 342, '2025-12-02 14:20:00'),
(3, 1, '计算机网络谢希仁第八版', '期末考完了，书本干净整洁，有少量铅笔标注可以擦掉', '轻微使用', 15.00, 59.00, '面交', '西区教学楼B栋', 'approved', 89, '2025-12-03 09:30:00'),
(3, 3, '小米台灯Pro', '护眼台灯，亮度可调，用了一个学期，功能完好', '轻微使用', 45.00, 169.00, '面交', '自取宿舍楼下', 'approved', 67, '2025-12-04 11:00:00'),
(4, 2, 'AirPods Pro 2代', '买了半年，降噪效果好，耳塞全套都在，充电盒有轻微划痕', '轻微使用', 850.00, 1899.00, '面交', '西区快递点', 'approved', 278, '2025-12-05 15:30:00'),
(4, 4, '优衣库羽绒服男L码', '去年双十一买的，穿了大概十次，洗过一次很干净，黑色百搭款', '几乎全新', 180.00, 499.00, '都可以', '邮寄或面交均可', 'approved', 123, '2025-12-06 16:40:00'),
(5, 5, '迪卡侬瑜伽垫加厚款', '练了几次瑜伽放弃了，垫子基本全新，带收纳袋', '几乎全新', 35.00, 89.00, '面交', '南区篮球场旁', 'approved', 45, '2025-12-07 08:00:00'),
(5, 1, '线性代数教材+习题集', '同济版线性代数和配套习题解答，两本一起卖', '轻微使用', 20.00, 65.00, '面交', '东区图书馆', 'approved', 78, '2025-12-08 10:15:00'),
(6, 2, '罗技G304无线鼠标', '游戏鼠标，手感不错，换了新的所以出掉，送鼠标垫', '明显使用', 80.00, 249.00, '面交', '北区快递站', 'approved', 112, '2025-12-09 13:45:00'),
(6, 6, '得力文具套装', '包含笔记本x3、中性笔x10、荧光笔x5、文件夹x2，适合开学囤货', '全新', 25.00, 68.00, '都可以', '校内可面交', 'approved', 34, '2025-12-10 14:30:00'),
(7, 3, '小熊电煮锅', '宿舍神器，煮面煮粥涮火锅都可以，1.5L容量，毕业带不走', '轻微使用', 30.00, 99.00, '面交', '南区宿舍', 'approved', 156, '2025-12-11 09:00:00'),
(7, 1, 'CET-6英语真题10套卷', '做了3套，剩余7套全新未拆，附赠词汇小册子', '几乎全新', 12.00, 39.80, '面交', '图书馆二楼', 'approved', 67, '2025-12-12 10:30:00'),
(8, 2, '小米充电宝20000mAh', '50W快充版，用了几个月，外观完好，出门必备', '轻微使用', 75.00, 199.00, '面交', '北区食堂', 'approved', 89, '2025-12-13 11:00:00'),
(8, 4, '匡威帆布鞋42码', '经典黑色款，穿了几次不太合脚，鞋底很干净', '几乎全新', 120.00, 369.00, '都可以', '校内面交或邮寄', 'approved', 56, '2025-12-14 14:00:00'),
(9, 5, '李宁羽毛球拍一对', '校运会买的，比赛完就没怎么用了，送6个羽毛球', '几乎全新', 60.00, 159.00, '面交', '体育馆门口', 'approved', 98, '2025-12-15 16:00:00'),
(9, 3, '飞利浦电动牙刷', 'HX6730型号，全新替换刷头x2，充电底座齐全', '轻微使用', 65.00, 299.00, '面交', '北区', 'approved', 134, '2025-12-16 09:30:00'),
(10, 1, '考研政治肖秀荣全套', '肖四肖八+精讲精练+1000题，上岸了全套出', '轻微使用', 40.00, 156.00, '面交', '东区自习室', 'approved', 213, '2025-12-17 10:00:00'),
(10, 2, '机械键盘IKBC C87', '红轴，打字手感好，PBT键帽，带原装键帽拔', '明显使用', 150.00, 399.00, '面交', '东区宿舍', 'approved', 87, '2025-12-18 15:00:00'),
(11, 6, '卡西欧科学计算器', 'fx-991CN X，考试必备，功能完好电池新换的', '轻微使用', 45.00, 139.00, '面交', '理工楼', 'approved', 76, '2025-12-19 11:30:00'),
(11, 3, '美的小风扇USB款', '夏天桌面小风扇，三档风速，Type-C充电，静音', '全新', 18.00, 49.00, '面交', '东区', 'approved', 43, '2025-12-20 14:00:00'),
(12, 1, 'Python编程从入门到实践', '学编程的好书，代码示例清晰，附赠学习笔记', '轻微使用', 30.00, 89.00, '面交', '图书馆', 'approved', 167, '2026-01-05 10:00:00'),
(12, 2, '小米手环8标准版', '运动监测很准，续航半个月，换了手表所以出', '轻微使用', 90.00, 249.00, '面交', '西区', 'approved', 101, '2026-01-06 09:00:00'),
(13, 4, '耐克运动T恤M码', '速干材质，跑步健身穿，白色，只穿过两次', '几乎全新', 55.00, 199.00, '都可以', '面交邮寄均可', 'approved', 38, '2026-01-07 14:00:00'),
(13, 5, '跳绳+哑铃套装', '减肥三件套，跳绳可计数，哑铃2kg一对，放弃健身了', '轻微使用', 40.00, 120.00, '面交', '南区宿舍', 'approved', 55, '2026-01-08 10:00:00'),
(14, 3, '折叠小桌板', '宿舍床上用的折叠桌，稳固耐用，可放笔记本电脑', '全新', 25.00, 69.00, '面交', '南区', 'approved', 89, '2026-01-09 15:00:00'),
(14, 1, '大学物理实验教程', '物理实验课教材，内有实验数据记录表，可参考', '轻微使用', 10.00, 35.00, '面交', '理工楼', 'approved', 23, '2026-01-10 11:00:00'),
(15, 2, 'Kindle Paperwhite 5', '32G版本，阅读神器，电子墨水屏不伤眼，送皮套', '几乎全新', 580.00, 1068.00, '面交', '南区图书馆', 'approved', 234, '2026-01-11 10:00:00'),
(3, 2, '联想鼠标垫+USB分线器', '大号游戏鼠标垫800x300mm，USB3.0四口分线器打包出', '轻微使用', 25.00, 79.00, '面交', '西区', 'pending', 0, '2026-02-15 10:00:00'),
(5, 3, '格力小太阳取暖器', '宿舍冬天取暖用的，两档调温，安全防倾倒', '轻微使用', 35.00, 99.00, '面交', '南区', 'pending', 0, '2026-02-16 09:00:00'),
(8, 1, '数据结构C语言版严蔚敏', '考研408必备，配有天勤和王道笔记', '明显使用', 18.00, 49.00, '面交', '北区', 'pending', 0, '2026-02-17 14:00:00');

-- 物品图片数据（使用占位路径，实际部署时替换）
INSERT INTO item_images (item_id, image_url, sort_order) VALUES
(1, 'default_book1.jpg', 0),
(2, 'default_ipad.jpg', 0),
(3, 'default_book2.jpg', 0),
(4, 'default_lamp.jpg', 0),
(5, 'default_airpods.jpg', 0),
(6, 'default_clothes1.jpg', 0),
(7, 'default_yoga.jpg', 0),
(8, 'default_book3.jpg', 0),
(9, 'default_mouse.jpg', 0),
(10, 'default_stationery.jpg', 0),
(11, 'default_pot.jpg', 0),
(12, 'default_book4.jpg', 0),
(13, 'default_powerbank.jpg', 0),
(14, 'default_shoes.jpg', 0),
(15, 'default_badminton.jpg', 0),
(16, 'default_toothbrush.jpg', 0),
(17, 'default_book5.jpg', 0),
(18, 'default_keyboard.jpg', 0),
(19, 'default_calculator.jpg', 0),
(20, 'default_fan.jpg', 0),
(21, 'default_book6.jpg', 0),
(22, 'default_band.jpg', 0),
(23, 'default_tshirt.jpg', 0),
(24, 'default_fitness.jpg', 0),
(25, 'default_desk.jpg', 0),
(26, 'default_book7.jpg', 0),
(27, 'default_kindle.jpg', 0),
(28, 'default_mousepad.jpg', 0),
(29, 'default_heater.jpg', 0),
(30, 'default_dsbook.jpg', 0);

-- 收藏数据
INSERT INTO favorites (user_id, item_id, create_time) VALUES
(3, 1, '2025-12-02 11:00:00'),
(3, 2, '2025-12-03 10:00:00'),
(4, 1, '2025-12-03 15:00:00'),
(4, 3, '2025-12-04 09:00:00'),
(5, 2, '2025-12-05 16:00:00'),
(5, 5, '2025-12-06 10:00:00'),
(6, 2, '2025-12-06 14:00:00'),
(6, 7, '2025-12-08 11:00:00'),
(7, 5, '2025-12-09 10:00:00'),
(7, 9, '2025-12-10 15:00:00'),
(8, 1, '2025-12-10 16:00:00'),
(8, 11, '2025-12-12 09:00:00'),
(9, 2, '2025-12-12 14:00:00'),
(9, 13, '2025-12-13 10:00:00'),
(10, 5, '2025-12-14 11:00:00'),
(10, 15, '2025-12-16 10:00:00'),
(11, 17, '2025-12-18 09:00:00'),
(12, 2, '2025-12-18 14:00:00'),
(12, 17, '2025-12-19 10:00:00'),
(13, 27, '2026-01-12 10:00:00'),
(14, 21, '2026-01-08 11:00:00'),
(15, 22, '2026-01-09 14:00:00');

-- 留言数据
INSERT INTO messages (item_id, from_user_id, to_user_id, content, is_read, create_time) VALUES
(1, 3, 2, '你好，这套高数书上面笔记多吗？能拍个内页照片看看吗？', 1, '2025-12-02 11:30:00'),
(1, 2, 3, '笔记挺工整的，主要是重点公式和定理的标注，我一会拍给你', 1, '2025-12-02 12:00:00'),
(2, 5, 2, 'iPad还在吗？有没有AppleCare？', 1, '2025-12-05 16:30:00'),
(2, 2, 5, '在的，没有AppleCare但一直戴壳贴膜，完全没有磕碰', 1, '2025-12-05 17:00:00'),
(5, 7, 4, 'AirPods还能讲价吗？800行不行？', 1, '2025-12-09 10:30:00'),
(5, 4, 7, '最低830，诚心出的价格已经很合适了', 1, '2025-12-09 11:00:00'),
(11, 8, 7, '电煮锅是什么颜色的？锅底有没有烧焦痕迹？', 1, '2025-12-12 09:30:00'),
(11, 7, 8, '白色的，锅底很干净，我平时都是煮面用，火力不大', 1, '2025-12-12 10:00:00'),
(17, 11, 10, '肖四肖八答案有标注吗？是今年最新版的吗？', 1, '2025-12-18 09:30:00'),
(17, 10, 11, '是2025版的，答案写在了另一本笔记上，书本本身很干净', 1, '2025-12-18 10:00:00'),
(27, 13, 15, 'Kindle屏幕有没有残影？电池续航还好吗？', 0, '2026-01-12 10:30:00'),
(21, 14, 12, 'Python这本书适合零基础吗？', 0, '2026-01-08 11:30:00'),
(22, 15, 12, '手环表盘能换吗，运动模式有哪些？', 0, '2026-01-09 14:30:00'),
(2, 6, 2, '请问iPad还可以面交吗？', 0, '2026-02-10 10:00:00'),
(15, 10, 9, '羽毛球拍是碳纤维的吗？', 0, '2026-02-12 15:00:00');

-- 交易数据
INSERT INTO trades (item_id, buyer_id, seller_id, status, remark, create_time, update_time) VALUES
(1, 3, 2, 'completed', '书本品相很好，笔记很有用，谢谢学长！', '2025-12-03 10:00:00', '2025-12-04 18:00:00'),
(3, 4, 3, 'completed', '拿到了，很满意', '2025-12-05 10:00:00', '2025-12-06 12:00:00'),
(5, 7, 4, 'completed', '降噪效果不错，830成交的', '2025-12-10 10:00:00', '2025-12-11 14:00:00'),
(7, 6, 5, 'completed', '垫子确实很新，好评', '2025-12-09 10:00:00', '2025-12-10 16:00:00'),
(11, 8, 7, 'completed', '电煮锅很好用，感谢', '2025-12-13 10:00:00', '2025-12-14 11:00:00'),
(4, 5, 3, 'completed', '台灯很亮，质量好', '2025-12-06 10:00:00', '2025-12-07 10:00:00'),
(9, 10, 6, 'completed', '鼠标手感好，带了鼠标垫很划算', '2025-12-12 14:00:00', '2025-12-13 10:00:00'),
(12, 9, 7, 'completed', '真题质量不错，感谢', '2025-12-14 10:00:00', '2025-12-15 09:00:00'),
(17, 11, 10, 'completed', '肖大大YYDS，资料很全', '2025-12-19 10:00:00', '2025-12-20 10:00:00'),
(2, 5, 2, 'accepted', '已确认购买，约好明天面交', '2025-12-06 10:00:00', '2025-12-06 14:00:00'),
(13, 9, 8, 'accepted', '约好周末交易', '2025-12-15 10:00:00', '2025-12-15 15:00:00'),
(15, 10, 9, 'pending', '想买这对球拍，方便什么时候交易？', '2025-12-17 10:00:00', '2025-12-17 10:00:00'),
(27, 13, 15, 'pending', '我想买这个Kindle，可以约在图书馆面交吗？', '2026-01-13 10:00:00', '2026-01-13 10:00:00'),
(21, 14, 12, 'pending', '请问可以便宜点吗？25元行吗？', '2026-01-09 10:00:00', '2026-01-09 10:00:00'),
(22, 15, 12, 'cancelled', '不好意思，我找到更便宜的了', '2026-01-10 10:00:00', '2026-01-11 09:00:00');

-- 公告数据
INSERT INTO announcements (admin_id, title, content, status, create_time) VALUES
(1, '欢迎使用校园闲置资源回收系统', '亲爱的同学们，校园闲置资源回收系统正式上线啦！大家可以在这里发布闲置物品、寻找心仪好物。让我们一起践行绿色校园理念，将闲置资源循环利用起来！\n\n使用指南：\n1. 注册账号并完善个人信息\n2. 拍照上传你的闲置物品\n3. 等待管理员审核通过\n4. 与买家沟通完成交易\n\n祝大家交易愉快！', 1, '2025-09-01 09:00:00'),
(1, '关于物品发布规范的通知', '为了维护平台的健康环境，请大家在发布物品时注意以下几点：\n\n1. 物品照片需真实清晰，至少上传一张实物图\n2. 物品描述需如实填写新旧程度\n3. 定价需合理，不得虚标价格\n4. 禁止发布违禁品、仿冒品等不合规物品\n5. 交易方式和地点请提前与买家协商好\n\n违规发布将被下架处理，严重者将禁用账号。', 1, '2025-09-15 10:00:00'),
(1, '毕业季闲置物品回收专场活动', '毕业季来临，为方便毕业生处理闲置物品，平台特别推出以下服务：\n\n1. 毕业生发布物品享受快速审核（2小时内）\n2. 设置毕业季专区，优先展示\n3. 支持批量发布功能\n4. 组织线下交易市集，时间另行通知\n\n请各位毕业生同学尽早整理物品发布上平台，让好物继续发光！', 1, '2025-12-01 08:00:00'),
(1, '寒假期间平台运营公告', '各位同学：\n\n寒假期间（1月15日-2月15日）平台正常运营，但物品审核时间可能延长至24小时。\n\n温馨提示：\n1. 寒假期间面交不太方便，建议选择邮寄方式\n2. 贵重物品交易请注意安全\n3. 如遇问题请通过留言联系管理员\n\n祝大家寒假愉快！', 1, '2026-01-10 09:00:00'),
(1, '新学期开学温馨提示', '新学期好！欢迎同学们回到校园！\n\n开学季是闲置交易的高峰期：\n1. 教材类物品需求量大，建议合理定价\n2. 面交请选择校内公共场所\n3. 发布物品前请检查物品状态是否符合描述\n4. 遇到纠纷请及时联系管理员处理\n\n新学期新气象，一起让闲置流转起来！', 1, '2026-02-16 08:00:00');
