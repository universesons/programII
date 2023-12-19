// router.js
import { createRouter, createWebHistory } from 'vue-router'
import Programming from '../Questionprogramming/programming.vue'
import Choice from '../Questionchoice/choice.vue'
import Answer from '../QuestionAnswer/answer.vue'
import SidePanel from '../sidepanel/Sidepanel.vue'  
import Login from '../loginPage/LoginPage.vue'
import Mid from '../mid/mid.vue'
const routes = [
  { path: '/programming', component: Programming },
  { path: '/choice', component: Choice },
  { path: '/answer', component: Answer },
  { path: '/sidepanel.html', component: SidePanel },
  { path: '/login',component: Login },
  { path: '/mid',component: Mid }  
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
