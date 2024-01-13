import { createRouter, createWebHistory } from 'vue-router'

import Programming from '../Pages/Question_Page/Questionprogramming/programming.vue'
import Choice from '../Pages/Question_Page/Questionchoice/choice.vue'
import Answer from '../Pages/Question_Page/QuestionAnswer/answer.vue'
import Login from '../Pages/Question_Page/loginPage/login.vue'
import Mid from '../Pages/Question_Page/Mid/mid.vue'

import SidePanel from '../Pages/Default_Page/sidepanel/sidepanel.vue'
import Newtab from '../Pages/Default_Page/newtab/newtab.vue' 

const routes = [
  { path: '/programming', component: Programming },
  { path: '/choice', component: Choice },
  { path: '/answer', component: Answer },
  { path: '/sidepanel.html', component: SidePanel },
  { path: '/login',component: Login },
  { path: '/mid',component: Mid },
  { path: '/newtab',component:Newtab}
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router