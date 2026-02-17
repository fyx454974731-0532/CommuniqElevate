import Vue from 'vue'
import VueRouter from 'vue-router'
import Layout from '../views/Menu.vue' // 引入布局组件
import RAView from '../views/RAView.vue'
import DIView from '@/views/DIView.vue'
import ASQView from '@/views/ASQView.vue'
import ReadingPage from '../views/ReadingView.vue'
import WritingView from '@/views/WritingView.vue'
import WritingScoreView from '@/views/WritingScoreView.vue'
import ListeningView from '@/views/ListeningView.vue'
import ListeningScoreView from '@/views/ListeningScoreView.vue'
import LoginPage from '../views/LoginView.vue'
import PostQuestionView from '@/views/PostQuestionView.vue'
import UserManage from '@/views/UserManage.vue'
// import HomeView from '@/views/HomeView.vue'
Vue.use(VueRouter)

const routes = [
  {
    path: '/speaking_1',
    component: Layout, // 统一使用 Layout
    children: [
      {
        path: '/speaking_1',
        name: 'Read Aloud',
        component: RAView
      },
      {
        path: '/speaking_2',
        name: 'Describe Image',
        component: DIView
      },
      {
        path: '/speaking_3',
        name: 'Answer Simple Question',
        component: ASQView
      },
      {
        path: '/writing',
        name: 'Writing',
        component: WritingView
      },
      {
        path: '/reading',
        name: 'Reading',
        component: ReadingPage
      },
      {
        path: '/listening',
        name: 'Listening',
        component: ListeningView
      },
      {
        path: '/listening_score',
        name: 'Listening_score',
        component: ListeningScoreView
      },
      {
        path: '/writing_score',
        name: 'Writing_score',
        component: WritingScoreView
      },
      {
        path: '/post_question',
        name: 'Post_question',
        component: PostQuestionView
      },
      {
        path: '/user_manage',
        name: 'User_manage',
        component: UserManage
      }
    ]
  },
  // {
  //   path: '/',
  //   name: 'home',
  //   component: HomeView
  // },
  {
    path: '/',
    redirect: '/login'
  },
  {
    path: '/login',
    name: 'login',
    component: LoginPage
  }
]

const router = new VueRouter({
  mode: 'history',
  base: process.env.BASE_URL,
  routes
})
// 🛡 全局路由守卫：判断是否登录
router.beforeEach((to, from, next) => {
  const publicPages = ['/login']
  const authRequired = !publicPages.includes(to.path)
  const isLoggedIn = !!localStorage.getItem('username')

  if (authRequired && !isLoggedIn) {
    next('/login')
  } else {
    next()
  }
})
export default router
