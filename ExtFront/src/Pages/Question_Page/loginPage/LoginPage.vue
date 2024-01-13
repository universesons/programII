<template>
  <main>
    <br>
    <div>
      <img src="../assets/HIT.png" alt="Logo" class="logo"/>
      <div class="login-container">
        <form @submit.prevent="login">
          <input type="email" v-model="email" placeholder="电子邮箱"/>
          <input type="password" v-model="password" placeholder="密码"/>
        </form>
        <a href="#" class="forgot-password">忘记密码?</a>
        <a href="#" class="register">注册用户</a>
        <button type="submit" @click="msgSubmit()">提交</button>
      </div>
      <div></div>
      <div></div>
      <div></div>
    </div>
    <router-view></router-view>
  </main>
</template>

<script>
import { ref, onMounted } from 'vue'
import { postAnswer } from '../../../api/api';

export default {
  data() {
    return {
      currentPage: 'login',
      email: '',
      password: ''
    }
  },
  methods: {
    msgSubmit () {
      postAnswer(this.password, this.email).then(res => {
        console.log(res)
      })
    }, // add a book to backend when click the button
    goToPage(page) {
      this.currentPage = page;
      this.$router.push('/' + page);
    }
  },
  setup() {
    const countSync = ref(0)
    const email = ref('') // 添加email属性
    const password = ref('') // 添加password属性

    onMounted(() => {
      chrome.storage.sync.get(['count'], (result) => {
        countSync.value = result.count || 0
      })
    })

    return {
      countSync,
      email,
      password
    }
  }
}
</script>

<style scoped>
  body {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh; /* 视口高度 */
    margin: 0;
    background-color: #f0f0f0; /* 背景颜色，根据需要调整 */
  }

  .login-container {
    width: 280px;
    background-color: white;
    border-radius: 10px;
    padding: 20px;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
  }
  
  .register{
    float: right;
    position: relative;
    left: -10px;
  }
  .logo {
    display: block;
    margin: auto;
    width: 80px; 
    height: auto; 
   }

   input[type="email"], input[type="password"] {
     width: 100%;
     max-width: 250px; 
     padding: 10px;
     margin-bottom: 20px; 
     border-radius:5px; 
     border: 1px solid #ccc; 
   }

   button {
     width: 100%; 
     max-width: 275px; 
     padding: 10px; 
     background-color: rgb(76, 153, 175); 
     color: white; 
     border-radius: 5px; 
   }
</style>
