<script>
import { postUrlTextMessage, postUrlVideoMessage ,isMarkedUrl,getPreInstallQuestions} from '../../../api/api.js'
export default {
data(){
  return{
    content: '',// 用户选取内容
    currentUrl:'',// 当前阅读页面的url
    contentId:-1,// 发送数据的Id
    receivedData:null,// 收到的数据
    isSidebarOpen:false,// sidebar状态
    isEditable:true,//是否可编辑
    videoTime:0,//视频播放时间
    scrollPostion:0,//滚动条位置
    qType:0,// 题目类型
    read_mode:true,//true为文本，false为视频
    qNum:0,// 题目数量
    qList:{},
    positionList_scroll:[],//滚动条位置列表
    qStemList:[],
    qAnsList:[],
    qAnalysisList:[],
    qTypeList:[],
    startTime: {
      hour: '00',
      minute: '00',
      second: '00',
      to_second:0
    },
    endTime: {
      hour: '00',
      minute: '00',
      second: '00',
      to_second:0
    },
    qId:0,
  }
},
methods: {
  //新建页面（浏览器中页面）
  CreateNewPage(page_url) {
    chrome.tabs.create({url: page_url})
  },
  //跳转页面（side中页面）
  gotoPage(page_url){
    window.location.href = page_url
  },
  //用户选取数据
  updateContent(changes, namespace) {
    for (let key in changes) {
      if (key === 'content') {
        let storageChange = changes[key]
        this.content = storageChange.newValue
      }
    }
  },
  //接收数据（根据id从数据库中抽取数据）
  // receiveData(id){
  //   getTextMessage(id)
  //     .then(data=>{
  //       this.receivedData = data
  //     })
  //     .catch(error=>console.error(error))
  // },
  //是否是标记过的页面
  isMarkedPages(){
    isMarkedUrl(this.currentUrl).then(data=>{
      this.qNum = data.qNum
    }).catch(error=>{
      console.error(error)
    })
  },
  isMarkedPages_async(){
    return isMarkedUrl(this.currentUrl).then(data=>{
      this.qNum = data.qNum
    }).catch(error=>{
      console.error(error)
    })
  },
  // 预生成题目的调用(根据url)(同步版本)
  getPreQuestionsByUrl(){
    getPreInstallQuestions(this.currentUrl).then(data=>{
      this.qList = data
    }).catch(error=>{
      console.error(error)
    })
  },
    // 预生成题目的调用(根据url)(异步版本)
  getPreQuestionsByUrl_async(){
    // 带then的本身已经是异步函数,不用加async,但要加返回值
    return getPreInstallQuestions(this.currentUrl).then(data=>{
      this.qList = data
    }).catch(error=>{
      console.error(error)
    })
  },
  //生成选择题
  async generateChoiceQuestion(){
    this.qType = 0
    if(this.read_mode == true){
      if(this.currentUrl&&this.content){
      console.log("111")
        this.contentId = await postUrlTextMessage(this.currentUrl,this.content,this.qType)
      console.log("222")
        localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
      }
    }    
    else if(this.read_mode == false){
      this.startTime.to_second = this.calculateToSeconds(this.startTime.hour,this.startTime.minute,this.startTime.second)
      this.endTime.to_second = this.calculateToSeconds(this.endTime.hour,this.endTime.minute,this.endTime.second)
      if((this.endTime.to_second>=this.startTime.to_second)&&this.currentUrl){
        this.contentId = await postUrlVideoMessage(this.currentUrl,this.startTime.to_second,this.endTime.to_second,this.qType)
        localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
      }
    }
    localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
    this.gotoPage('../../../../HTML/subHTML/QuestionChoice.html')
  },
  // 生成填空题
  async generateGapFillingQuestion(){
    this.qType = 1
    if(this.read_mode == true){
      if(this.currentUrl&&this.content){
        this.contentId = await postUrlTextMessage(this.currentUrl,this.content,this.qType)
        localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
      }
    }    
    else if(this.read_mode == false){
      this.startTime.to_second = this.calculateToSeconds(this.startTime.hour,this.startTime.minute,this.startTime.second)
      this.endTime.to_second = this.calculateToSeconds(this.endTime.hour,this.endTime.minute,this.endTime.second)
      if((this.endTime.to_second>=this.startTime.to_second)&&this.currentUrl){
        this.contentId = await postUrlVideoMessage(this.currentUrl,this.startTime.to_second,this.endTime.to_second,this.qType)
        localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
      }
    }
    localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
    this.gotoPage('../../../../HTML/subHTML/QuestionGapFilling.html')
  },
  //生成简答题
  async generateShortAnswerQuestion(){
    this.qType = 2
    if(this.read_mode == true){
      if(this.currentUrl&&this.content){
        this.contentId = await postUrlTextMessage(this.currentUrl,this.content,this.qType)
        localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
      }
    }    
    else if(this.read_mode == false){
      this.startTime.to_second = this.calculateToSeconds(this.startTime.hour,this.startTime.minute,this.startTime.second)
      this.endTime.to_second = this.calculateToSeconds(this.endTime.hour,this.endTime.minute,this.endTime.second)
      if((this.endTime.to_second>=this.startTime.to_second)&&this.currentUrl){
        this.contentId = await postUrlVideoMessage(this.currentUrl,this.startTime.to_second,this.endTime.to_second,this.qType)
        localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
      }
    }
    localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
    this.gotoPage('../../../../HTML/subHTML/QuestionAnswer.html')
  },
  //生成编程题
  async generateProgrammingQuestion(){
    this.qType = 3
    if(this.read_mode == true){
      if(this.currentUrl&&this.content){
        this.contentId = await postUrlTextMessage(this.currentUrl,this.content,this.qType)
        localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
      }
    }    
    else if(this.read_mode == false){
      this.startTime.to_second = this.calculateToSeconds(this.startTime.hour,this.startTime.minute,this.startTime.second)
      this.endTime.to_second = this.calculateToSeconds(this.endTime.hour,this.endTime.minute,this.endTime.second)
      if((this.endTime.to_second>=this.startTime.to_second)&&this.currentUrl){
        this.contentId = await postUrlVideoMessage(this.currentUrl,this.startTime.to_second,this.endTime.to_second,this.qType)
        localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
      }
    }
    localStorage.setItem('contentId', JSON.stringify({contentId: this.contentId}));
    this.gotoPage('../../../../HTML/subHTML/QuestionProgramming.html')
  },
  //写死循环会把插件干崩溃，用侦听器吧
  async popProblem(){
    await this.getUrl_async()
    console.log("url:",this.currentUrl)
    await this.isMarkedPages_async()
    console.log("mark:",this.qNum)
    await this.getPreQuestionsByUrl_async()
    console.log("question:",this.qList)
    let i = 0
    for(i = 0;i<this.qNum;i++){
      this.positionList_scroll.push(this.qList["questions"][i]["position"])
      this.qTypeList.push(this.qList["questions"][i]["qtype"])
      this.qStemList.push(this.qList["questions"][i]["qstem"])
      this.qAnsList.push(this.qList["questions"][i]["answer"])
      this.qAnalysisList.push(this.qList["questions"][i]["analysis"])
    }
  },
    //这个貌似没用，因为监听页面滚动条是contentscript的功能，应该只是测试用的
  moniterLearningProgress(){
    let scrollTop = document.documentElement.scrollTop || document.body.scrollTop
    // console.log("滚动距离" + scrollTop)
    alert("滚动距离" + scrollTop)
  },
  //弹出chrome自带的通知
  popNotification(notice){
    // 弹出通知
      if (!("Notification" in window)) {
      alert("当前浏览器不支持桌面通知")
    } else if (Notification.permission === "granted") {
      const notification = new Notification(notice)
    } else if (Notification.permission !== "denied") {
      Notification.requestPermission().then((permission) => {
        if (permission === "granted") {
          const notification = new Notification(notice)
        }
      })
    }
  },
  //这个函数忘了是干啥的了
  listenToBackground() {
      chrome.runtime.onConnect.addListener((port) => {
        if (port.name === 'background-sidepanel-link') {
          port.onMessage.addListener((message) => {
            console.log(message.toSidePanel)
          })
        }
      })
  },
  // 显示当前页面的url
  getUrl(){
    chrome.runtime.sendMessage({action:'getUrl'},(response)=>{
      this.currentUrl = response.url
    })
  },
  getUrl_async(){
      return new Promise((resolve, reject) => {
      chrome.runtime.sendMessage({action:'getUrl'},(response)=>{
        this.currentUrl = response.url
        resolve()
      })
    })
  },
  // 调整侧边栏是否展开
  shiftSidebarStatus(){
    this.isSidebarOpen = !this.isSidebarOpen
  },
  //调整可编辑模式
  shiftEditStatus(){
    this.isEditable = !this.isEditable
    this.getUrl()
  },
  // 发送暂停视频指令（未成功）
  pauseVideo() {
    chrome.runtime.sendMessage({action: 'pauseVideo'})
    console.log("执行")
  },
  //更新content
  updateInnerContent(event) {
    this.content = event.target.innerText
  },
  //上传文件(不知道这个通信函数能不能用？)
  uploadFile(event){
    const file = event.target.files[0]
    uploadFile(file).then(data=>{
      console.log("upload file successfully!")
    }).catch(error=>{
      console.log("upload file failed")
    })
  },
  //转换显示模式（视频还是文本）
  shiftReadMode(){
    this.read_mode = !this.read_mode
  },
  //计算时间为秒
  calculateToSeconds(h,m,s){
    return 3600*parseInt(h)+60*parseInt(m)+parseInt(s)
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

  // 监听视频播放进度
  chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
      if (request.currentTime) {
          this.videoTime = request.currentTime;
      }
  })

  chrome.runtime.onMessage.addListener((request,sender,sendRequest)=>{
    if(request.scrollPosition){
      this.scrollPostion=parseInt(request.scrollPosition)
      if(this.qNum>0){
        if(this.scrollPostion == this.positionList_scroll[this.qId]){
          console.log("测的是",this.qId,this.positionList_scroll[this.qId])
          this.popNotification("测试")
          //跳转之后导致页面被销毁，需要保证组件存活
          switch(this.qTypeList[this.qId]){
            case(0):
            this.gotoPage('../../../../HTML/subHTML/QuestionChoice.html')
              break
            case(1):
            this.gotoPage('../../../../HTML/subHTML/QuestionGapFilling.html')
              break
            case(2):
            this.gotoPage('../../../../HTML/subHTML/QuestionAnswer.html')
              break
            case(3):
            this.gotoPage('../../../../HTML/subHTML/QuestionProgramming.html')
              break
            default:
              console.log("错误")
              break
          }
          this.qId++
        }
      }
    }
  })

  chrome.runtime.sendMessage({action:'getUrl'},(response)=>{
    this.currentUrl = response.url
    console.log("url:",this.currentUrl)
  })

},
beforeDestroy() {
    chrome.storage.onChanged.removeListener(this.updateContent)
  },
updated(){
    chrome.runtime.sendMessage({action:'getUrl'},(response)=>{
      this.currentUrl = response.url
      console.log("url:",this.currentUrl)
    })
  }
}


</script>

<template>
  <div class="panel">
    <div class="header">
      <div class="side-btn-box">
        <button class="side-btn" @click="shiftSidebarStatus"><i class="bi bi-list"></i></button> 
      </div>
          <div class="sidebar" :style="{width:sideBarWidth}">
            <a href="javascript:void(0)" class="closebtn" @click="shiftSidebarStatus">×</a>
            <a href="../../../../HTML/subHTML/InstructionPage.html">chat</a>
            <a href="../../../../HTML/subHTML/HistoryPage.html">history</a>
            <a href="../../../../HTML/subHTML/PreInstall.html">preInstall</a>
            <a href="#">test</a>
          </div>
      <h1 class="title">{{ receivedData }}</h1>
      <h2>{{ contentId }}</h2>
      test :{{ qId }}
    </div>
    <div>
      <input type="file" @change="uploadFile">
    </div>
    <div v-if="read_mode == true" class="content-box" :contenteditable="isEditable" @input="updateInnerContent" >
      {{ content }}
      <!-- qList:{{  }} -->
      <!-- <div class="pasteImage-box" @paste="pasteImg" v-html="img"></div> -->
    </div>
    <div v-if="read_mode == false" class="time-selector-box">
      <div class="time-selector">
        <!-- <input type="number" id="time-box" min="0" max="23" :value="startTime.hour" >  -->
        <input type="number" id="time-box" min="0" max="23" v-model="startTime.hour" >
        <label for="start-hour">时</label>
        <input type="number" id="time-box" min="0" max="59" v-model="startTime.minute"> 
        <label for="start-minute">分</label>
        <input type="number" id="time-box" min="0" max="59" v-model="startTime.second">
        <label for="start-second">秒</label>

    </div>
    <div class="time-selector">
        <input type="number" id="time-box" min="0" max="23" v-model="endTime.hour"> 
        <label for="end-hour">时</label>
        <input type="number" id="time-box" min="0" max="59" v-model="endTime.minute"> 
        <label for="end-minute">分</label>
        <input type="number" id="time-box" min="0" max="59" v-model="endTime.second">
        <label for="end-second">秒</label>
      </div>
    </div>
    <div class="function-box">
      <div class="combination">
        <div class="function-btn-box">
          <button class="function-btn" @click="getUrl"><i class="bi bi-link-45deg"></i></button>
        </div>
        <div class="function-discription">url</div>
      </div>
      <div class="combination">
        <div class="function-btn-box">
          <button class="function-btn" @click="popNotification"><i class="bi bi-bell"></i></button>
        </div>
        <div class="function-discription">notify</div>
      </div>
      <div class="combination">
        <div class="function-btn-box">
          <button class="function-btn" @click="CreateNewPage('../../../../HTML/subHTML/WelcomePage.html')"><i class="bi bi-box-arrow-in-right"></i></button>
        </div>
        <div class="function-discription">login</div>
      </div>
      <div class="combination">
        <div class="function-btn-box">
          <button class="function-btn" @click="shiftReadMode"><i class="bi bi-box-arrow-in-up"></i></button>
        </div>
        <div class="function-discription">shift</div>
      </div>
    </div>
    <div class="function-box">
      <div class="combination">
        <div class="function-btn-box">
          <button class="function-btn" @click="pauseVideo"><i class="bi bi-clock"></i></button>
        </div>
        <div class="function-discription">{{videoTime}}</div>
      </div>
      <div class="combination">
        <div class="function-btn-box">
          <button class="function-btn" @click="getUrl"><i class="bi bi-hourglass-split"></i></button>
        </div>
        <div class="function-discription">{{ scrollPostion }}</div>
      </div>
      <div class="combination">
        <div class="function-btn-box">
          <button class="function-btn" @click="popProblem"><i class="bi bi-link-45deg"></i></button>
        </div>
        <div class="function-discription">qList</div>
      </div>
      <div class="combination">
        <div class="function-btn-box">
          <button class="function-btn" @click="isMarkedPages"><i class="bi bi-link-45deg"></i></button>
        </div>
        <div class="function-discription">{{ qNum }}</div>
      </div>
    </div>

    <div class="affirm">
      <button class="affirm-btn" @click="shiftEditStatus">
        确认
      </button>
    </div>
    <div class="footer">
      <div class="btn-box">
        <button class="box-btn" @click="generateChoiceQuestion">选择</button>
        <button class="box-btn" @click="generateGapFillingQuestion">填空</button>
        <button class="box-btn" @click="generateShortAnswerQuestion">简答</button>
        <button class="box-btn" @click="generateProgrammingQuestion">编程</button>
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
  display: flex; 
  justify-content: flex-start; 
  align-items: center; 
  margin-left: -20px;
  margin-top: -20px;
  margin-right :-20px ;
  /* border: 1px solid; */
}
.side-btn-box{
  /* border: 1px solid; */
  margin-top: -20px;
  margin-left: 10px;
}
.side-btn{
  background-color: transparent;
  transition: color 0.3s ease;
  border: none;
  font-size: 20px;
  color: gray;
}
.side-btn:hover{
  cursor: pointer;
  /* transform: scale(1.2); */
  color: #f1f1f1;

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
  padding-left: 10px;
  padding-bottom: 200px;
  padding-top: 10px;
  padding-right: 10px;
  margin-bottom: 20px;
  background-color: #fff;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
  overflow-y: auto;
}
.pasteImage-box{
  border: 1px solid;
}
.function-btn-box{
}
.function-box{
  display: flex;
  flex-direction: row;
  justify-content: space-between; 
  border-radius: 10px;
  padding: 20px 20px 20px 20px;
  margin-bottom: 20px;
}
.combination{
  margin-top: -20px;
  margin-bottom: -20px; 
  height: auto;
  padding: 0px 8px 0px 8px;
  /* border: 1px solid rgb(154, 153, 153); */
}
.function-btn {
  color: gray;
  transition: transform 0.3s ease;
}

.function-btn:hover {
  cursor: pointer;
  transform: scale(1.5);
  color: rgb(0, 17, 255);
}

.function-btn {
  background-color: transparent;
  border: none;
}
.function-discription {
  text-align: center;
  color: rgb(154, 153, 153);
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
  overflow-wrap: break-word;
}
.logo {
  position: absolute;
  top: 10px;
  right: 10px;
  width: 50px; 
}
.time-selector-box{
  height: 35%;
  display: flex;
  flex-direction:column;
  justify-content: space-between;
  margin-top: 10px;
  margin-bottom: 10px;
}
.time-selector {
  height: 40%;
  display: flex;
  justify-content: space-between;
  margin-top: 10px;
  margin-bottom: 10px;
}
.time-selector input[type="number"] {
  font-size: 40px;
  text-align: center;
}
.time-selector label {
}
#time-box{
  height: 80%;
  width: 20%;
  border-radius: 10px;
  background-color: transparent;

}
</style>
