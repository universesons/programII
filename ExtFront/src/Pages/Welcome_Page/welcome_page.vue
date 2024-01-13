<script>
export default {
methods: {
    handleClick(page_url) {
    chrome.tabs.create({url: page_url});
    },
    gotoPage(page_url){
        window.location.href = page_url;
    }
}
}
</script>

<template>
    <div class="login-container">
      <h1 class="title">欢迎界面</h1>
      <form class="login-form">
        <div class="input-field">
          <label for="username">用户名</label>
          <input type="text" id="username" v-model="username" required>
        </div>
        <div class="input-field">
          <label for="password">密码</label>
          <input type="password" id="password" v-model="password" required>
        </div>
        <button type="submit" class="submit-btn">登录</button>
      </form>
    </div>
  </template>
  
  <style scoped>
  .login-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 100vh;
    background-color: #f5f5f5;
  }
  
  .title {
    font-size: 2rem;
    color: #333;
    margin-bottom: 20px;
  }
  
  .login-form {
    display: flex;
    flex-direction: column;
    width: 300px;
    padding: 20px;
    border-radius: 10px;
    background-color: #fff;
    box-shadow: 0 0 10px rgba(0,0,0,0.1);
  }
  
  .input-field {
    display: flex;
    flex-direction: column;
    margin-bottom: 20px;
  }
  
  .input-field label {
    margin-bottom: 10px;
  }
  
  .input-field input {
    padding: 10px;
    border-radius: 5px;
    border: 1px solid #ccc;
  }
  
  .submit-btn {
    padding: 10px;
    border-radius: 5px;
    border: none;
    background-color: #0ee0ef;
    color: #fff;
    cursor: pointer;
  }
  </style>
  