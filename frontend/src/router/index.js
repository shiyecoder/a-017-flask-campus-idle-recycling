import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/login', name: 'Login', component: () => import('../views/Login.vue') },
  { path: '/register', name: 'Register', component: () => import('../views/Register.vue') },
  {
    path: '/',
    component: () => import('../components/UserLayout.vue'),
    redirect: '/home',
    children: [
      { path: 'home', name: 'Home', component: () => import('../views/user/Home.vue') },
      { path: 'items', name: 'Items', component: () => import('../views/user/Home.vue') },
      { path: 'item/:id', name: 'ItemDetail', component: () => import('../views/user/ItemDetail.vue') },
      { path: 'publish', name: 'Publish', component: () => import('../views/user/PublishItem.vue'), meta: { auth: true } },
      { path: 'edit/:id', name: 'EditItem', component: () => import('../views/user/PublishItem.vue'), meta: { auth: true } },
      { path: 'my-items', name: 'MyItems', component: () => import('../views/user/MyItems.vue'), meta: { auth: true } },
      { path: 'my-favorites', name: 'MyFavorites', component: () => import('../views/user/MyFavorites.vue'), meta: { auth: true } },
      { path: 'my-trades', name: 'MyTrades', component: () => import('../views/user/MyTrades.vue'), meta: { auth: true } },
      { path: 'messages', name: 'Messages', component: () => import('../views/user/Messages.vue'), meta: { auth: true } },
      { path: 'announcements', name: 'Announcements', component: () => import('../views/user/Announcements.vue') },
      { path: 'profile', name: 'Profile', component: () => import('../views/user/Profile.vue'), meta: { auth: true } }
    ]
  },
  {
    path: '/admin',
    component: () => import('../components/AdminLayout.vue'),
    redirect: '/admin/dashboard',
    meta: { auth: true, admin: true },
    children: [
      { path: 'dashboard', name: 'Dashboard', component: () => import('../views/admin/Dashboard.vue') },
      { path: 'users', name: 'UserManage', component: () => import('../views/admin/UserManage.vue') },
      { path: 'items', name: 'ItemAudit', component: () => import('../views/admin/ItemAudit.vue') },
      { path: 'categories', name: 'CategoryManage', component: () => import('../views/admin/CategoryManage.vue') },
      { path: 'trades', name: 'TradeManage', component: () => import('../views/admin/TradeManage.vue') },
      { path: 'announcements-manage', name: 'AnnouncementManage', component: () => import('../views/admin/AnnouncementManage.vue') },
      { path: 'profile', name: 'AdminProfile', component: () => import('../views/admin/AdminProfile.vue') }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const user = JSON.parse(localStorage.getItem('user') || '{}')

  if (to.meta.auth && !token) {
    next('/login')
  } else if (to.meta.admin && user.role !== 'admin') {
    next('/home')
  } else {
    next()
  }
})

export default router
