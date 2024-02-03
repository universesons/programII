<script>
import { getTextMessage,postTextMessage } from '../../../api/api.js'
import * as utils from './utils.js'
export default {
data(){
  return{
    content: '',
    useless: '',
    currentUrl:'',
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
  <div class="panel">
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
        <!-- <button @click = "()=>{content = null}">清除</button> -->
    </div>
    <div>
      <img src="../../../assets/HIT.png" class="logo">
    </div>
    <div class="content-box">
      <div class="content">
        {{ content }}
      </div>
    </div>
    <div class="footer">
      <div class="btn-footer-container">
        <div class="btn-box">
          <button @click="gotoPage('../../../../HTML/subHTML/QuestionProgramming.html')" class="btn">编程</button>
          <button @click="gotoPage('../../../../HTML/subHTML/QuestionChoice.html')" class="btn">选择</button>
          <button @click="gotoPage('../../../../HTML/subHTML/QuestionAnswer.html')" class="btn">回答</button>
          <button @click="gotoPage('../../../../HTML/subHTML/PreInstall.html')" class="btn">预设</button>
        </div>
        <div class="footer">
          <p>当前浏览页面：{{ currentUrl }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
body, html {
  height: 100%;
  margin: 0;
}
.panel {
  padding: 20px;
  background-color: #f5f5f5;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 100%;
  min-height: calc(100% - 120px); 
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
}

.btn{
  position: relative;
  background: #0ee0ef;
  background: radial-gradient(hsl(140, 1%, 40%), hsl(0, 0%, 69%));
  font-size: 1rem;
  text-shadow: 0 -1px 0 #c3af07;
  color: white;
  border: 1px solid hsl(54, 100%, 20%);
  border-radius: 1em;
  height: 60px;
  width: 60px;
  z-index: 4;
  outline: none;
  margin: 8px;
  transition: all 0.3s ease;
}

.title {
  text-align: center;
  color: #333;
  font-size: 1.5rem;
  margin-bottom: 20px;
}

.content-box {
  border: 1px solid #ccc;
  border-radius: 10px;
  padding: 20px;
  margin-bottom: 20px;
  background-color: #fff;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
}

.btn:hover {
  transform: scale(1.1);
}

.btn:active{
  top: 2px;
  box-shadow: inset 0 1px 0 hsl(54, 100%, 50%),
              0 2px 0 hsl(54, 100%, 16%),
              0 3px 0 hsl(54, 100%, 14%),
              0 4px 0 hsl(54, 100%, 12%),
              0 5px 0 hsl(54, 100%, 10%),
              0 6px 0 hsl(54, 100%, 8%),
              0 7px 0 hsl(54, 100%, 6%);
}

.btn-box {  
  display: flex;  
  justify-content: space-between;  
  flex-wrap: wrap;
  margin-top: auto;
  width: 100%;
}

.content {
  margin-top: 20px;
  font-size: 1.2rem;
  color: #333;
}

.footer {
  margin-top: 20px;
  text-align: center;
  color: #aaa;
  width: 100%;
}

.logo {
  position: absolute;
  top: 10px;
  right: 10px;
  width: 50px; 
}

.btn-footer-container {
  position: fixed;
  bottom: 0;
}
</style>
