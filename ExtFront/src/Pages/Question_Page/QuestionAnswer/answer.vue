<template>
  <div id="app">
    <div class="header">
      <div class="return">
        <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
          <i class="bi bi-arrow-left"></i>
        </button>
      </div>
    </div>
    <div id="main-content">
      <h1>header部分</h1>
      <p>问题部分</p>
    </div>
    <div id="reply-area">
      <div id="reply-header">
        <h2>&nbsp;回答</h2>
        <div>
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

#reply-body {
  padding: 10px;
  height: calc(100% - 50px);
  display: flex;
  flex-direction: column;
}
.header{
  height: 25px;

}
.return{
    margin-top: 5px;
    margin-left: 5px;
    border: 0;
    display:flex;
    justify-content:center;
    align-items:center;
    width:25px;
    height:25px;
    font-size:30px;
    color:#969ba3;
    background-color:#fff;
    cursor:pointer;
    transition:all .3s;
}
.return:hover{
    color:#000000;
    transform:scale(1.2)
}
.bi-arrow-left{
  font-size: 25px;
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
  