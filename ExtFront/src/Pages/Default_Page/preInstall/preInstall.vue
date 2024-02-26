<script>
import * as apis from '../../../api/api.js'
export default {
  data() {
    return {
      scrollPosition: 0, // 用于存储滚动条的位置
      content:'',//选取页面内容
      contentId:-1,
      receivedData:null,
      currentUrl:'',
      isMarked:false,// 如果该页面被标记了，就变为true
      questionId:0,
      questionType:-1,
      questionStem:"题干",
      questionAnswer:'答案',
      questionAnalysis:'解析',
      selectedPage:'preview',
      test:0,
      scrollPositionList:[],//用于存储一系列滚动条位置
      PositionAndQuestion:{
        popPosition: -1,
        Question:''
      },
      qNums:0,//题目数量
      read_mode:true,//1为文本，0为视频
    }
  },
  methods: {
    //页面跳转
    gotoPage(page_url){
      window.location.href = page_url
    },
    // 发送一个消息来激活主页面的遮罩页面
    //不知道为什么成功不了那就暂时搁置
    openOverplay(){
      chrome.runtime.sendMessage({action:"openOverlay"})
      this.test = 100
    },
    // 弹出chrome通知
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
    //记录当前
    documentScrollPosition(){
      this.scrollPositionList.push(this.scrollPosition)
      this.qNums +=1
    },
    //在当前文字页面设置题目
    //记录题目
    recordQuestion(){
      //1.this.currentUrl:
      apis.recordQuestion(this.currentUrl,this.scrollPosition,this.questionId,this.questionType,this.questionStem,this.questionAnswer,this.questionAnalysis)
      this.isMarked = true
    },
    //生成题目，核心是多次生成
    //除此之外，还需要一个确认过程
    generateQuestions(){
      apis.PregenerateProblems(this.currentUrl,this.content,this.questionType).then(data => {
        this.questionStem = data.stem
        this.questionAnalysis = data.analysis
        this.questionAnswer = data.answer
      }).catch(error => {
        console.error(error)
      })
    },
    confirm(){
      apis.recordQuestion(this.currentUrl,this.scrollPosition,this.read_mode,this.questionId,this.questionType,this.questionStem,this.questionAnswer,this.questionAnalysis)
    },
    // 分页面选择
    selectPage(pageNumber) {
      this.selectedPage = 'page' + pageNumber;
      this.questionType = pageNumber;
    },
    //更新content
    updateContent(changes, namespace) {
      for (let key in changes) {
        if (key === 'content') {
          let storageChange = changes[key]
          this.content = storageChange.newValue
        }
      }
    },
    //获取url
    getUrl(){
      chrome.runtime.sendMessage({action:'getUrl'},(response)=>{
        this.currentUrl = response.url
      })
    },
  },
  mounted() {
    //监听滚动条
    chrome.runtime.onMessage.addListener((request,sender,sendRequest)=>{
    if(request.scrollPosition){
      this.scrollPosition=parseInt(request.scrollPosition)
    }
  })
  //监听content
    chrome.storage.onChanged.addListener(this.updateContent)
    this.getUrl()
  }, 
  beforeDestroy() {
    chrome.storage.onChanged.removeListener(this.updateContent)
  },
  
}
</script>

<template>
  <div class="header">
    {{ scrollPosition }}
    {{ test }}
    {{ scrollPositionList }}
    {{ currentUrl }}
    <br>qtype {{ questionType }}<br>
    {{ questionStem }}
    {{ questionAnswer }}
    {{ questionAnalysis }}
  </div>
  <div class="body">
    <div>
      <button @click="read_mode = !read_mode">{{ read_mode }}</button>
      <button @click="documentScrollPosition">
        设置弹出
      </button>
      <button @click="generateQuestions">
        生成题目
      </button>
      <button @click="confirm">
        确认无误
      </button>
      <!-- <el-button type="primary">
        Primary
      </el-button> -->
      {{ content }}
    </div>
  </div>
  <div class="PreviewPage-box">
    <button @click="selectPage(0)">Page 1</button>
    <button @click="selectPage(1)">Page 2</button>
    <button @click="selectPage(2)">Page 3</button>
    <button @click="selectPage(3)">Page 4</button>

    <div v-if="selectedPage === 'preview'">
      preview
    </div>
    <div v-else-if="selectedPage === 'page0'">
      page{{ questionType }}
      <div class="scrollable-content">
      <div class="stem" >
        题目：{{ questionStem }}
      </div>
      <div class="answer" v-if="isShowAnswer">
        {{ questionAnswer }}
      </div>
      <div class="analysis" v-if="isShowAnswer">
        {{ questionAnalysis }}
      </div>
      <!-- 选择题选项部分 -->
      <div class="options">
        <div class="option">
          <input type="radio" id="optionA" name="option" value="A">
          <label for="optionA">A. {{ optionA }}</label>
        </div>
        <div class="option">
          <input type="radio" id="optionB" name="option" value="B">
          <label for="optionB">B. {{ optionB }}</label>
        </div>
        <div class="option">
          <input type="radio" id="optionC" name="option" value="C">
          <label for="optionC">C. {{ optionC }}</label>
        </div>
        <div class="option">
          <input type="radio" id="optionD" name="option" value="D">
          <label for="optionD">D. {{ optionD }}</label>
        </div>
        <div id="num">1/10</div>
      </div>
     
    </div>
    </div>
    <div v-else-if="selectedPage === 'page1'">
      page{{ questionType }}
      <!-- 填空 -->
      <div class="stem" >
        题目：{{ questionStem }}
      </div>
      <div class="answer" v-if="isShowAnswer">
        {{ questionAnswer }}
      </div>
      <div class="analysis" v-if="isShowAnswer">
        {{ questionAnalysis }}
      </div>
    </div>
    <div v-else-if="selectedPage === 'page2'">
      page{{ questionType }}
      <!-- 简答 -->
      <div class="stem" >
        题目：{{ questionStem }}
      </div>
      <div class="answer" v-if="isShowAnswer">
        {{ questionAnswer }}
      </div>
      <div class="analysis" v-if="isShowAnswer">
        {{ questionAnalysis }}
      </div>
    </div>
    <div v-else-if="selectedPage === 'page3'">
      page{{ questionType }}
      <!-- 仿真（编程） -->
      <div class="stem" >
        题目：{{ questionStem }}
      </div>
      <div class="answer" v-if="isShowAnswer">
        {{ questionAnswer }}
      </div>
      <div class="analysis" v-if="isShowAnswer">
        {{ questionAnalysis }}
      </div>
    </div>
  </div>
  <div class="footer">
  </div>
</template>