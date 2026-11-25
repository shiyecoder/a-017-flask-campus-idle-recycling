import request from '../utils/request'

// ======== 认证 ========
export const login = data => request.post('/auth/login', data)
export const register = data => request.post('/auth/register', data)
export const changePassword = data => request.post('/auth/change_password', data)

// ======== 用户 ========
export const getProfile = () => request.get('/user/profile')
export const updateProfile = data => request.put('/user/profile', data)
export const getUserList = params => request.get('/user/list', { params })
export const changeUserStatus = data => request.put('/user/status', data)
export const getUserDetail = id => request.get(`/user/detail/${id}`)

// ======== 物品 ========
export const publishItem = data => request.post('/item/publish', data)
export const updateItem = (id, data) => request.put(`/item/update/${id}`, data)
export const deleteItem = id => request.delete(`/item/delete/${id}`)
export const getMyItems = params => request.get('/item/my', { params })
export const getItemList = params => request.get('/item/list', { params })
export const getItemDetail = id => request.get(`/item/detail/${id}`)
export const getAuditList = params => request.get('/item/audit/list', { params })
export const auditItem = (id, data) => request.put(`/item/audit/${id}`, data)
export const offShelfItem = (id, data) => request.put(`/item/off_shelf/${id}`, data)
export const getAllItems = params => request.get('/item/all', { params })

// ======== 分类 ========
export const getCategoryList = () => request.get('/category/list')
export const getAllCategories = params => request.get('/category/all', { params })
export const addCategory = data => request.post('/category/add', data)
export const updateCategory = (id, data) => request.put(`/category/update/${id}`, data)
export const deleteCategory = id => request.delete(`/category/delete/${id}`)

// ======== 交易 ========
export const createTrade = data => request.post('/trade/create', data)
export const getMyTrades = params => request.get('/trade/my', { params })
export const acceptTrade = id => request.put(`/trade/accept/${id}`)
export const completeTrade = id => request.put(`/trade/complete/${id}`)
export const cancelTrade = id => request.put(`/trade/cancel/${id}`)
export const getAllTrades = params => request.get('/trade/all', { params })

// ======== 收藏 ========
export const toggleFavorite = data => request.post('/favorite/toggle', data)
export const getMyFavorites = params => request.get('/favorite/my', { params })
export const removeFavorite = id => request.delete(`/favorite/remove/${id}`)

// ======== 消息 ========
export const sendMessage = data => request.post('/message/send', data)
export const getMyMessages = params => request.get('/message/my', { params })
export const readMessage = id => request.put(`/message/read/${id}`)
export const readAllMessages = () => request.put('/message/read_all')
export const getUnreadCount = () => request.get('/message/unread_count')
export const getItemMessages = id => request.get(`/message/item/${id}`)

// ======== 公告 ========
export const getPublicAnnouncements = params => request.get('/announcement/public', { params })
export const getAdminAnnouncements = params => request.get('/announcement/list', { params })
export const addAnnouncement = data => request.post('/announcement/add', data)
export const updateAnnouncement = (id, data) => request.put(`/announcement/update/${id}`, data)
export const deleteAnnouncement = id => request.delete(`/announcement/delete/${id}`)

// ======== 统计 ========
export const getOverview = () => request.get('/stats/overview')
export const getUserTrend = () => request.get('/stats/user_trend')
export const getCategoryDistribution = () => request.get('/stats/category_distribution')
export const getTradeDaily = () => request.get('/stats/trade_daily')
export const getItemStatus = () => request.get('/stats/item_status')
export const getItemTrend = () => request.get('/stats/item_trend')
export const getCategoryTrade = () => request.get('/stats/category_trade')

// ======== 上传 ========
export const uploadUrl = '/api/upload'
