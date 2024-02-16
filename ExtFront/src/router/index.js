import { createRouter, createWebHistory } from 'vue-router'

import Programming from '../Pages/Question_Page/Questionprogramming/programming.vue'
import Choice from '../Pages/Question_Page/Questionchoice/choice.vue'
import Answer from '../Pages/Question_Page/QuestionAnswer/answer.vue'
import preInstall from '../Pages/Default_Page/preInstall/preInstall.vue'

import SidePanel from '../Pages/Default_Page/sidepanel/sidepanel.vue'
import Newtab from '../Pages/Default_Page/newtab/newtab.vue' 

const routes = [
  { path: '/programming', component: Programming },
  { path: '/choice', component: Choice },
  { path: '/answer', component: Answer },
  { path: '/sidepanel.html', component: SidePanel },
  { path: '/newtab',component:Newtab},
  { path: '/preInstall',component:preInstall}
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router