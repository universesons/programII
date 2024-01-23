<script>
import { getTextMessage,postTextMessage } from '../../../api/api.js'
import * as utils from './utils.js'
export default {
data(){
  return{
    content: ''
  }
},
methods: {
  CreateNewPage(page_url) {
    chrome.tabs.create({url: page_url});
    },
  gotoPage(page_url){
    window.location.href = page_url;
  },
  updateContent(changes, namespace) {
    for (let key in changes) {
      if (key === 'content') {
        let storageChange = changes[key];
        this.content = storageChange.newValue;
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
  moniterLearningProgress(){
    // 监听用户的学习进度
  },
  popProblem(){
    // 弹出问题
  },
  // CaptureImg(){
  //   utils.CaptureScreen()
  // },
  CaptureScreen(){
    // 屏幕截图功能
    let canvas = document.createElement('canvas');
    let ctx = canvas.getContext('2d');

    // 声明变量
    let startX, startY, endX, endY;

    document.addEventListener('mousedown', function(e) {
        // 记录鼠标按下的位置
        startX = e.pageX;
        startY = e.pageY;
    });

    document.addEventListener('mouseup', async function(e) {
        // 记录鼠标释放的位置
        endX = e.pageX;
        endY = e.pageY;

        // 设置canvas的宽度和高度为鼠标选定的范围
        canvas.width = endX - startX;
        canvas.height = endY - startY;

        // 获取屏幕的媒体流
        let stream = await navigator.mediaDevices.getDisplayMedia({video: true});
        let video = document.createElement('video');
        video.srcObject = stream;
        await new Promise(resolve => video.onplaying = resolve);
        
        // 将媒体流绘制到canvas上
        ctx.drawImage(video, startX, startY, endX - startX, endY - startY, 0, 0, endX - startX, endY - startY);

        // 将canvas上的图像转换为DataURL
        let url = canvas.toDataURL('image/png');

        // 创建一个新的<a>元素，设置它的href属性为DataURL，download属性为文件名
        let a = document.createElement('a');
        a.href = url;
        a.download = 'screenshot.png';

        // 模拟点击这个<a>元素，将截图保存到本地
        a.click();
    });
}
},
// 当存储的数据发生变化时，就会调用updateContent方法
mounted() {
  chrome.storage.onChanged.addListener(this.updateContent);
},
// 移除了这个事件监听器，以防止在组件销毁后继续触发更新
beforeDestroy() {
  chrome.storage.onChanged.removeListener(this.updateContent);
},
}

</script>

<template>
  <div class="panel">
    <h1 class="title">header部分（未确定）</h1>
    <div>
      <button @click = "CreateNewPage('../../../../HTML/subHTML/WelcomePage.html')">登录页面</button>
      <button @click = "CaptureScreen()">截图</button>
      <!-- <button @click = ""></button> -->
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
          <button @click="sendContent()" class="btn">发送信息</button>
        </div>
        <div class="footer">
          <p>footer部分（未确定）</p>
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
