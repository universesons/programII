import { createApp } from 'vue'
import router from '../router'  
import SidePanel from './SidePanel.vue'

createApp(SidePanel).use(router).mount('#app')
