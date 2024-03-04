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
      questionDescription:'题目描述',
      options:{},
      optionA:'显示错误',
      optionB:'显示错误',
      optionC:'显示错误',
      optionD:'显示错误',
      scrollPositionList:[],//用于存储一系列滚动条位置
      qNums:0,//题目数量
      read_mode:true,//1为文本，0为视频
      pageId:0,//页面编号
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
        if (questionType == 0) {
          this.questionStem = this.parseStem_choice(this.questionStem)
          console.log("选择题格式化成功")
        }else if(this.questionType == 1){
          this.questionStem = this.parseStem_Filling(this.questionStem)
          // let container = document.getElementsByClassName('stem')
          // container.innerHTML = this.questionStem
        }
      }).catch(error => {
        console.error(error)
      })
    },
    confirm(){
      apis.recordQuestion(this.currentUrl,this.scrollPosition,this.read_mode,this.questionId,this.questionType,this.questionStem,this.questionAnswer,this.questionAnalysis)
      // this.qNums+=1
      apis.postUrl(this.currentUrl,this.qNums)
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
    gotoPage(page_url){
        window.location.href = page_url;
    },
    parseStem_choice(){
      console.log("开始解析")
      const stemRegex = /^(.*?)选项:/s;
      const optionsRegex = /选项:(.*)$/s;
      const stemMatch = this.questionStem.match(stemRegex)
      const optionsMatch = this.questionStem.match(optionsRegex)
      console.log(1)
      // console.log(stemMatch)
      console.log(2)
      // console.log(optionsMatch)
      this.questionDescription = stemMatch
      if(stemMatch && optionsMatch) {
        this.questionDescription = stemMatch[1].trim()
        const optionsArray = optionsMatch[1].trim().split(/(?=A:|B:|C:|D:)/)
        this.options = optionsArray.reduce((acc, option) => {
          const [key, value] = option.split(/:(.+)/)
          acc[`option${key}`] = value.trim()
          return acc
        }, {})
        // console.log(this.questionDescription)

        this.optionA = this.options.optionA
        this.optionB = this.options.optionB
        this.optionC = this.options.optionC
        this.optionD = this.options.optionD
      } else {
        console.error('Matching failed')
      }
    },
    // 填空题模式解析，重点是要把__换成能填的input等
    // 风格极度混乱
    parseStem_Filling(text){
        return text.replace(/_/g, '<input type="text" />')
    },
    testttt(){
      apis.qpreInstallTest(9).then(data => {
        this.questionStem = data.stem
        this.questionAnalysis = data.analysis
        this.questionAnswer = data.answer
        this.questionStem = this.parseStem_choice(this.questionStem)
        // let container = document.getElementsByClassName('stem')
        // container.innerHTML = this.questionStem
        console.log(">????????????")

      }).error(error=>{
        console.error(error)
      })
    }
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
  <div class="panel">
    <div class="header">
      <div class="return">
          <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
          <i class="bi bi-arrow-left-short"></i>
          </button>
      </div>
      {{ scrollPositionList }}
      <!-- {{ questionAnalysis }}
      {{ questionAnswer }}
      {{ questionStem }} -->
      <br>qtype {{ questionType }}<br>
      qNum:{{ qNums }}<br>
      readMode:{{ read_mode }}<br>
      position:{{ scrollPosition }}<br>

    </div>
    <div class="body">
      <div>
        <button @click="read_mode = !read_mode">{{ read_mode == true ? "文本":"视频" }}</button>
        <button @click="documentScrollPosition">
          设置弹出
        </button>
        <button @click="generateQuestions">
          生成题目
        </button>
        <button @click="confirm">
          确认无误
        </button>
        <button @click="testttt">
          测试函数
        </button>
        <!-- <el-button type="primary">
          Primary
        </el-button> -->
        <div contenteditable="true">
          {{ content }}
        </div>
      </div>
    </div>
    <div class="question-show-box">
      <div class="question-button-box">
        <button @click="selectPage(0)">选择</button>
        <button @click="selectPage(1)">填空</button>
        <button @click="selectPage(2)">简答</button>
        <button @click="selectPage(3)">编程</button>
      </div>
      <div v-if="selectedPage === 'preview'" class="question-box">
        preview
      </div>
      <div v-else-if="selectedPage === 'page0'" class="question-box">
        <!-- page{{ questionType }} -->
        <!-- <div class="scrollable-content"> -->
        <div class="stem-choice" contenteditable="true" :text="questionStem" @input="questionStem = $event.target.innerText">
          {{ questionDescription }}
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
        </div>
          <div class="answer-choice" contenteditable="true" :text="questionAnswer" @input="questionAnswer = $event.target.innerText">
            {{ questionAnswer }}
          </div>
          <div class="analysis-choice" contenteditable="true" :text="questionAnalysis" @input="questionAnalysis = $event.target.innerText">
            {{ questionAnalysis }}
          </div>
          <!-- <div id="num">1/10</div> -->

      
      <!-- </div> -->
      </div>
      <div v-else-if="selectedPage === 'page1'" class="question-box">
        <!-- page{{ questionType }} -->
        <!-- 填空 -->
        <div class="stem" contenteditable="true" :text="questionStem" @input="questionStem = $event.target.innerText">
          {{ questionStem }}
        </div>
        <div class="answer" contenteditable="true" :text="questionAnswer" @input="questionAnswer = $event.target.innerText">
          {{ questionAnswer }}
        </div>
        <div class="analysis" contenteditable="true" :text="questionAnalysis" @input="questionAnalysis = $event.target.innerText">
          {{ questionAnalysis }}
        </div>
      </div>
      <div v-else-if="selectedPage === 'page2'" class="question-box">
        <!-- page{{ questionType }} -->
        <!-- 简答 -->
        <div class="stem" contenteditable="true" :text="questionStem" @input="questionStem = $event.target.innerText">
          {{ questionStem }}
        </div>
        <div class="answer" contenteditable="true" :text="questionAnswer" @input="questionAnswer = $event.target.innerText">
          {{ questionAnswer }}
        </div>
        <div class="analysis" contenteditable="true" :text="questionAnalysis" @input="questionAnalysis = $event.target.innerText">
          {{ questionAnalysis }}
        </div>
      </div>
      <div v-else-if="selectedPage === 'page3'" class="question-box">
        <!-- page{{ questionType }} -->
        <!-- 仿真（编程） -->
                <div class="stem" contenteditable="true" :text="questionStem" @input="questionStem = $event.target.innerText">
          {{ questionStem }}
        </div>
        <div class="answer" contenteditable="true" :text="questionAnswer" @input="questionAnswer = $event.target.innerText">
          {{ questionAnswer }}
        </div>
        <div class="analysis" contenteditable="true" :text="questionAnalysis" @input="questionAnalysis = $event.target.innerText">
          {{ questionAnalysis }}
        </div>
      </div>
    </div>
    <div class="footer">
      当前浏览页面:{{ currentUrl }}
    </div>
  </div>
</template>

<style scoped>
.panel{
  /* padding: 20px; */
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 96vh;
  /* box-shadow: 0 0 10px rgba(0,0,0,0.1); */
  border: 1px solid;

}
.header{
  /* margin: -20px; */
  border: 1px solid;

}
.body{
  border: 1px solid;

}
.question-show-box{
  border: 1px solid;
  height: 60%;
  display: flex;
  flex-direction: column;
  /* margin: -20px; */
}
.question-button-box{
  height: 10%;
}
.question-box{
  height: 90%;
  display: flex;
  flex-direction: column;
  border: 1px solid;
  overflow-y: auto;
  padding-bottom: 0;
  /* margin-bottom: 0; */
}

.stem{
  flex: 1;
  border: 1px solid;
  overflow-y: auto;
}

.answer{
  flex: 1;
  border: 1px solid;
  overflow-y: auto;
}
.analysis{
  flex: 1;
  border: 1px solid;
  overflow-y: auto;
}

.stem-choice{
  flex-basis: 20%;
  border: 1px solid;
  overflow-y: auto;
}

.options{
  flex-basis: 30%;
  border: 1px solid;
  overflow-y: auto;
}

.answer-choice{
  flex-basis: 23%;
  border: 1px solid;
  overflow-y: auto;
}

.analysis-choice{
  flex-basis: 25%;
  border: 1px solid;
  overflow-y: auto;
}
.footer{
  width: auto;
  text-align: center;
  color: #aaa;
  /* bottom: 0; */
  border: 1px solid;
  background-position-y: fixed;
  bottom: 0;
  overflow-wrap: break-word;
  /* margin: -20px; */
}
.return{
    /* margin-top: 5px; */
    /* margin-left: 5px; */
    border: 0;
    display:flex;
    justify-content:center;
    align-items:center;
    width:25px;
    height:25px;
    font-size:30px;
    color:#969ba3;
    background-color:transparent;
    cursor:pointer;
    transition:all .3s;
}
.return:hover{
  color:#000000;
  transform:scale(1.2)
}
</style>