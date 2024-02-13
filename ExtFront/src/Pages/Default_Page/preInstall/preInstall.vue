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
      questionStem:{},
      questionAnswer:'答案',
      questionAnalysis:'解析',
      selectedPage:'preview'
    }
  },
  methods: {
    //页面跳转
    gotoPage(page_url){
      window.location.href = page_url
    },
    // 发送一个消息来激活主页面的遮罩页面
    openOverplay(){
      chrome.runtime.sendMessage({action:"openOverlay"})
      this.test = 100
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
    generateQuestions(questionType){
      apis.postTextMessage(this.content).then(data => {
        this.contentId = data.id
        apis.getTextMessage(this.contentId)
          .then(data=>{
            this.receivedData = data
          })
          .catch(error=>console.error(error))
      }).catch(error => {
        console.error(error)
      })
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
  }, 
  beforeDestroy() {
    chrome.storage.onChanged.removeListener(this.updateContent)
  },
  
}
</script>





<template>
  <div class="header">
    {{ scrollPosition }}
  </div>
  <div class="body">
    <div>
      <button>
        设置弹出
      </button>
      <button>
        生成题目
      </button>
      <button>
        确认无误
      </button>
      <el-button type="primary">
        Primary
      </el-button>
      {{ content }}
    </div>
  </div>
  <div class="PreviewPage-box">
    <button @click="selectPage(1)">Page 1</button>
    <button @click="selectPage(2)">Page 2</button>
    <button @click="selectPage(3)">Page 3</button>
    <button @click="selectPage(4)">Page 4</button>

    <div v-if="selectedPage === 'preview'">
      preview
    </div>
    <div v-else-if="selectedPage === 'page1'">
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
    <div v-else-if="selectedPage === 'page2'">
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
    <div v-else-if="selectedPage === 'page3'">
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
    <div v-else-if="selectedPage === 'page4'">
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