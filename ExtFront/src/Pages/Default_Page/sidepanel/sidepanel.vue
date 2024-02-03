<script>
import { getTextMessage,postTextMessage } from '../../../api/api.js'
import * as utils from './utils.js'
export default {
data(){
  return{
    content: '',
    useless: '',
    currentUrl:'',
    isSidebarOpen:false
  }
},
methods: {
  CreateNewPage(page_url) {
    chrome.tabs.create({url: page_url})
    },
  gotoPage(page_url){
    window.location.href = page_url
  },
  updateContent(changes, namespace) {
    for (let key in changes) {
      if (key === 'content') {
        let storageChange = changes[key]
        this.content = storageChange.newValue
      }
    }
  },
  sendContent() {
    postTextMessage(this.content).then(response => {
      console.log(response.data)
    }).catch(error => {
      console.error(error)
    })
  },
  isMarkedPages(){
    
    return true
  },
  moniterLearningProgress(){
    // 监听用户的学习进度
    //监听scroll
    let scrollTop = document.documentElement.scrollTop || document.body.scrollTop
    // console.log("滚动距离" + scrollTop)
    alert("滚动距离" + scrollTop)
  },
  popProblem(){
    //弹出问题
  },
  popNotification(){
    // 弹出通知
      if (!("Notification" in window)) {
      alert("当前浏览器不支持桌面通知")
    } else if (Notification.permission === "granted") {
      const notification = new Notification("测试通知")
    } else if (Notification.permission !== "denied") {
      Notification.requestPermission().then((permission) => {
        if (permission === "granted") {
          const notification = new Notification("测试通知")
        }
      })
    }
  },
  listenToBackground() {
      chrome.runtime.onConnect.addListener((port) => {
        if (port.name === 'background-sidepanel-link') {
          port.onMessage.addListener((message) => {
            console.log(message.toSidePanel)
          })
        }
      })
  },
  getUrl(){
  // 显示当前页面的url
    chrome.runtime.sendMessage({action:'getUrl'},(response)=>{
      this.currentUrl = response.url
    })
  },
  shiftSidebarStatus(){
    this.isSidebarOpen = !this.isSidebarOpen
  },
},
computed:{
  sideBarWidth(){
    return this.isSidebarOpen? '250px':'0'
  }
},
mounted() {
  chrome.storage.onChanged.addListener(this.updateContent)
  this.listenToBackground()
  // this.listenUrlChange()
},
beforeDestroy() {
  chrome.storage.onChanged.removeListener(this.updateContent)
},
}

</script>

<template>
  <!-- <div class="panel">
    <div class="logo-container">
      <img src="../../../assets/HIT.png" class="logo">
    </div>
    <h1 class="title">header部分（未确定）</h1>
    <div>
      <button @click = "CreateNewPage('../../../../HTML/subHTML/WelcomePage.html')">登录页面</button>
      <input type="checkbox">
        <button @click="getUrl">记录页面url</button>
        <button @click="gotoPage('../../../../HTML/subHTML/InstructionPage.html')">说明书页面</button>
        <button @click="popNotification">弹出消息提示有最新消息</button>
        <input type="file" id="myFile">
        <button>上传</button>
        <button @click="sendContent()">发送信息</button>
    </div>
    <div class="content-box" >
      <div class="content" >
        {{ content }}
      </div>
    </div>
    <div class="footer">
      <div class="btn-footer-container">
        <div class="btn-box">
          <button @click="gotoPage('../../../../HTML/subHTML/PreInstall.html')" class="btn">预设</button>
        </div>
        <div class="footer">
          <p>当前浏览页面：{{ currentUrl }}</p>
        </div>
      </div>
    </div>
  </div> -->


  <div class="panel">
    <div class="header">
        <button class="openbtn" @click="shiftSidebarStatus">☰</button> 
          <div class="sidebar" :style="{width:sideBarWidth}">
            <a href="javascript:void(0)" class="closebtn" @click="shiftSidebarStatus">×</a>
            <a href="#">test</a>
            <a href="#">test</a>
            <a href="#">test</a>
            <a href="#">test</a>
          </div>
      <h1 class="title">header</h1>
    </div>
    <div class="content-box">
      {{ content }}
    </div>
    <div class="function-box">
      <button class="function-btn" @click="getUrl">url</button>
      <button class="function-btn" @click = "CreateNewPage('../../../../HTML/subHTML/WelcomePage.html')">login</button>
      <button class="function-btn" @click="popNotification">Notify</button>
      <button class="function-btn" @click="sendContent()">发送</button>
    </div>
    <div class="function-box">
      <button class="function-btn">上传</button>
      <button class="function-btn"></button>
      <button class="function-btn"></button>
      <button class="function-btn"></button>
    </div>

    <div class="affirm">
      <button class="affirm-btn">
        确认
      </button>
    </div>
    <div class="footer">
      <div class="btn-box">
        <button class="box-btn" @click="gotoPage('../../../../HTML/subHTML/QuestionProgramming.html')">编程</button>
        <button class="box-btn" @click="gotoPage('../../../../HTML/subHTML/QuestionChoice.html')">选择</button>
        <button class="box-btn" @click="gotoPage('../../../../HTML/subHTML/QuestionAnswer.html')">简答</button>
        <button class="box-btn" ></button>
      </div>
      <p>当前浏览页面：{{ currentUrl }}</p>
    </div>
  </div>
</template>

<style scoped>
.panel {
  padding: 20px;
  background-color: #f5f5f5;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 89vh;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
  
}

.header{
  display: flex; /* 添加这一行 */
  justify-content: flex-start; /* 修改这一行 */
  align-items: center; /* 添加这一行 */
  margin-left: -20px;
  margin-top: -20px;
  margin-right :-20px ;
}

.sidebar {
  height: 100%;
  width: 0;
  position: fixed;
  z-index: 1;
  top: 0;
  left: 0;
  background-color: #ffffff;
  overflow-x: hidden;
  transition: 0.5s;
  padding-top: 60px;
}

.sidebar a {
  padding: 8px 8px 8px 32px;
  text-decoration: none;
  font-size: 25px;
  color: #818181;
  display: block;
  transition: 0.3s;
}

.sidebar a:hover {
  color: #f1f1f1;
}

.sidebar .closebtn {
  position: absolute;
  top: 0;
  right: 25px;
  font-size: 36px;
  margin-left: 50px;
}

.sidebar-btn{

}

.title {
  text-align: center;
  color: #333;
  font-size: 1.5rem;
  margin-bottom: 20px;
  width: 60%;
}


.content-box {
  border: 1px solid #ccc;
  border-radius: 10px;
  padding: 100px;
  margin-bottom: 20px;
  background-color: #fff;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
  overflow-y: auto;
}
.content {

}
.function-box{
  display: flex;
  flex-direction: row;
  justify-content: space-between; 
  border-radius: 10px;
  padding: 20px 20px 20px 20px;
  margin-bottom: 20px;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
}
.function-btn{
   margin-top: -20px;
   margin-bottom: -20px; 
   width: 40px; 
   height: auto; 
}
.affirm{
  border-radius: 10px;
  padding: 0; 
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
  margin-bottom :10px; ;
}
.affirm-btn{
   margin: 0; 
   width: 100%; 
   height: 40px;
   border-radius: 10px;
   background-color: rgb(210, 211, 215);
}

.btn-box {  
  display: flex;
  flex-direction: row;
  justify-content: space-between; 
  border-radius: 10px;
  padding: 20px 20px 20px 20px;
  margin-bottom: 0px;
}
.box-btn{
  margin-top: -20px;
   margin-bottom: -20px; 
   width: 60px; 
   height: 60px;
   border-radius: 10px;
}

.footer{
  width: auto;
  margin-bottom: -20px;
  margin-top: 0px;
  margin-left: -20px;
  margin-right: -20px;
  text-align: center;
  color: #aaa;
}
.logo {
  position: absolute;
  top: 10px;
  right: 10px;
  width: 50px; 
}



























</style>
