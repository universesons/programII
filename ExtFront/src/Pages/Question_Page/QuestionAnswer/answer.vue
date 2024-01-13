<template>
  <div id="app">
    <div id="main-content">
      <h1>header部分</h1>
      <p>问题部分</p>
    </div>
    <div id="reply-area">
      <div id="reply-header">
        <h2>&nbsp;回答</h2>
        <div>
          <button class="reply-button" @click="gotoPage('../../../../../sidepanel.html')">返回</button>
          <button class="reply-button">不会</button>
          <button class="reply-button">跳过</button>
          <button class="reply-button">提交</button>
        </div>
      </div>
      <div id="reply-body">
        <textarea v-model="reply" placeholder="请输入你的回答..."></textarea>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      reply: '' // 绑定回复文本框的数据
    }
  },
  methods:{
    gotoPage(page_url){
        window.location.href = page_url;
      },
  }
}
</script>

<style>
#app {
  display: flex;
  flex-direction: column;
  height: 100vh;
}
#main-content {
  flex: 1;
  overflow-y: auto;
}
#reply-area {
  position: fixed;
  bottom: 5px;
  left: 0;
  width: 100%;
  height: 30%;
  background-color: #f2f2f2;
}
#reply-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 5px;
  border-bottom: 1px solid #ccc;
}
.reply-button {
  margin-left: 6px;
  padding: 10px 10px;
  font-size: 16px;
  border: none;
  border-radius: 5px;
  background-color: #3498db;
  color: white;
  cursor: pointer;
  transition: background-color 0.3s;
}
.reply-button:hover {
  transform: scale(1.05);
  background-color: #3498db;
}
#reply-body {
  padding: 10px;
  height: calc(100% - 50px); /* 减去 header 的高度和下方的 padding */
  display: flex;
  flex-direction: column;
}
textarea {
  width: 100%;
  height: 90%;
  bottom: 10px;
  /* flex:1; */
  padding: 10px;
  font-size: 16px;
  border: none;
  border-radius: 5px;
  resize: none;
  box-sizing: border-box;
}
</style>
  