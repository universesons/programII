<template>
  <div class="container">
    <div class="header">
      <div class="return">
        <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
          <i class="bi bi-arrow-left"></i>
        </button>
      </div>
    </div>
    <div class="scrollable-content">
      <!-- {{ selectedOption }} -->
      <div class="stem" >
        <!-- 题目：{{ questionStem }} -->
        <div v-html="markdown.render(questionDescription)"></div>
      </div>
      <div class="answer" v-if="isShowAnswer">
        <div v-html="markdown.render(questionAnswer)"></div>
      </div>
      <div class="analysis" v-if="isShowAnswer">
        <div v-html="markdown.render(questionAnalysis)"></div>
      </div>
      <!-- 选择题选项部分 -->
      <div class="options">
        <div class="option">
          <input type="radio" id="optionA" name="option" value="A" v-model="selectedOption">
          <label for="optionA" :class="optionAClass">A. {{ optionA }}</label>
        </div>
        <div class="option">
          <input type="radio" id="optionB" name="option" value="B" v-model="selectedOption">
          <label for="optionB" :class="optionBClass">B. {{ optionB }}</label>
        </div>
        <div class="option">
          <input type="radio" id="optionC" name="option" value="C" v-model="selectedOption">
          <label for="optionC" :class="optionCClass">C. {{ optionC }}</label>
        </div>
        <div class="option">
          <input type="radio" id="optionD" name="option" value="D" v-model="selectedOption">
          <label for="optionD" :class="optionDClass">D. {{ optionD }}</label>
        </div>
        <!-- <div id="num">1/10</div> -->
      </div>
     
    </div>
    <div class="button-container">
      <button class="button" @click="showNotUnderstand">不会</button>
      <button class="button" @click="confirmQuestion">确认</button>
      <button class="button" @click="skipQuestion">跳过</button>
      <button class="button" @click="testttt">测试</button>
    </div>
  </div>
</template>

<script>
import * as apis from '../../../api/api.js'

import MarkdownIt from "markdown-it"
import MarkdownItAbbr from "markdown-it-abbr"
import MarkdownItAnchor from "markdown-it-anchor"
import MarkdownItFootnote from "markdown-it-footnote"
import MarkdownItHighlightjs from "markdown-it-highlightjs"
import MarkdownItSub from "markdown-it-sub"
import MarkdownItSup from "markdown-it-sup"
import MarkdownItTasklists from "markdown-it-task-lists"
import MarkdownItTOC from "markdown-it-toc-done-right"

export default {
  data() {
    return {
      content:'',
      options:{},
      optionA:'显示错误',
      optionB:'显示错误',
      optionC:'显示错误',
      optionD:'显示错误',
      questionStem:'题干部分测试',
      questionDescription:'纯题干',//真正的题干
      questionAnswer:'答案',
      questionAnalysis:'解析',
      isShowAnswer:false,
      receivedObject:'null',
      contentId:-1,
      selectedOption:'',
      isConfirmed: false,// 是否点击过确认按钮
      markdown: new MarkdownIt()  
                    .use(MarkdownItAbbr)
                    .use(MarkdownItAnchor)
                    .use(MarkdownItFootnote)
                    .use(MarkdownItHighlightjs)
                    .use(MarkdownItSub)
                    .use(MarkdownItSup)
                    .use(MarkdownItTasklists)
                    .use(MarkdownItTOC) 
    }
  },
  methods: {
    showAnswer(){
      this.isShowAnswer = !this.isShowAnswer
    },
    //确认
    //变色效果不会写
  confirmQuestion() {
    // 清除所有选项的颜色
      this.optionAClass = ''
      this.optionBClass = ''
      this.optionCClass = ''
      this.optionDClass = ''

      // 根据选择的选项和正确答案来设置颜色
      if (this.selectedOption == this.questionAnswer) {
        this['option' + this.selectedOption + 'Class'] = 'correct'
      } else {
        this['option' + this.selectedOption + 'Class'] = 'incorrect'
        this['option' + this.questionAnswer + 'Class'] = 'correct'
      }

      // 确认按钮已被点击
      this.isConfirmed = true

      // 使用 nextTick 来等待 DOM 更新
      this.$nextTick(() => {
        // 这里的代码会在 DOM 更新后立即执行
        this.optionAClass = this.optionAClass
        this.optionBClass = this.optionBClass
        this.optionCClass = this.optionCClass
        this.optionDClass = this.optionDClass
      })
      this.showAnswer()
    },
    //不会
    showNotUnderstand() {
    },
    //跳过
    skipQuestion() {
    },
    //更新显示内容函数
    updateContent(changes, namespace) {
      for (let key in changes) {
        if (key === 'content') {
          let storageChange = changes[key]
          this.content = storageChange.newValue
        }
      }
    },
    gotoPage(page_url){
      window.location.href = page_url
    },
    //根据题目id调取题目
    ReceiveQuestion(QuestionId){
      apis.getTextMessage(QuestionId).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
        this.parseStem()
      })
    },
    //正则表达式解析题干
    parseStem(){
      const stemRegex = /^(.*?)选项:/s;
      const optionsRegex = /选项:(.*)$/s;
      const stemMatch = this.questionStem.match(stemRegex)
      const optionsMatch = this.questionStem.match(optionsRegex)
      this.questionDescription = stemMatch
      if(stemMatch && optionsMatch) {
        this.questionDescription = stemMatch[1].trim()
        const optionsArray = optionsMatch[1].trim().split(/(?=A:|B:|C:|D:)/)
        this.options = optionsArray.reduce((acc, option) => {
          const [key, value] = option.split(/:(.+)/)
          acc[`option${key}`] = value.trim()
          return acc
        }, {})

        this.optionA = this.options.optionA
        this.optionB = this.options.optionB
        this.optionC = this.options.optionC
        this.optionD = this.options.optionD
      } else {
        console.error('Matching failed')
      }
    },
    testttt(){
      apis.qTest(4)
    }
  },
  mounted() {
    chrome.storage.onChanged.addListener(this.updateContent)
    // this.ReceiveQuestion(34)// 测试用34
    // this.parseStem()
    // this.testttt()
    let param = JSON.parse(localStorage.getItem('contentId')).contentId
    console.log(param)
    this.contentId = param.id
    this.ReceiveQuestion(this.contentId)
  },
  beforeDestroy() {
    chrome.storage.onChanged.removeListener(this.updateContent)
  },
  // computed: {
  //   optionAClass: function() {
  //       if (this.selectedOption === 'A') {
  //           return this.questionAnswer === 'A' ? 'correct' : 'incorrect'
  //       } else if (this.questionAnswer === 'A') {
  //           return 'correct'
  //       }
  //   },
  //   optionBClass: function() {
  //       if (this.selectedOption === 'B') {
  //           return this.questionAnswer === 'B' ? 'correct' : 'incorrect'
  //       } else if (this.questionAnswer === 'B') {
  //           return 'correct'
  //       }
  //   },    
  //   optionCClass: function() {
  //       if (this.selectedOption === 'C') {
  //           return this.questionAnswer === 'C' ? 'correct' : 'incorrect'
  //       } else if (this.questionAnswer === 'C') {
  //           return 'correct'
  //       }
  //   },    
  //   optionDClass: function() {
  //       if (this.selectedOption === 'D') {
  //           return this.questionAnswer === 'D' ? 'correct' : 'incorrect'
  //       } else if (this.questionAnswer === 'D') {
  //           return 'correct'
  //       }
  //   },
  // },

}

</script>
<style scoped>

.container {
  position: relative;
  height: 100vh;
  padding-bottom: 100px; 
}

.stem {
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  /* overflow-y: auto;  */
  height: auto; 
  border: 1px solid ;
}
.answer{
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  border: 1px solid ;
}
.analysis{
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  border: 1px solid ;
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
    background-color:transparent;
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
.button-container {
  left: 0;
  position: fixed;
  bottom: 0;
  width: 100%;
  display: flex;
  justify-content: space-between;
  padding: 20px;
  box-sizing: border-box;
  background-color: #f2f2f2;
}

.button {
  padding: 10px 20px;
  background-color: #3498db;
  color: #fff;
  border: none;
  cursor: pointer;
  text-align: center;
  text-decoration: none;
  font-size: 16px;
  line-height: 1;
  letter-spacing: 2px;
  border-radius: 5px;
  transition: all 0.3s ease-in-out;
}

.button:hover {
  transform: scale(1.05);
  background-color: #2c81bf;
}

.scrollable-content {
  height: calc(100% - 100px);
  overflow-y: auto;
  padding-bottom: 120px;
}

.options {
  position: fixed;
  bottom: 55px;
  left: 0;
  right: 0;
  padding: 20px;
  box-sizing: border-box;
  background-color: #f2f2f2;
  z-index: 1;
}

#num{
  font-size: larger;
  text-align: center;
}

.option:hover {
  transform: scale(1.05);
  color:#2c81bf;
}

.option {
  margin-bottom: 10px;
  
}

input[type="radio"] {
  display: none;
  
}

label {
  display: block;
  padding: 10px;
  border: 1px dashed;
  border-color: rgb(1, 30, 62);
  border-radius: 5px;
  cursor: pointer;
  box-shadow: 0 0 10px rgba(0,0,0,0.2);
}

input[type="radio"]:checked + label:not(.correct):not(.incorrect) {
  background-color: #3498db;
  color: #fff;
}

input[type="radio"]:checked + label.correct {
  background-color: rgb(27, 224, 27) !important; 
  color: #fff !important; 
}

input[type="radio"]:checked + label.incorrect {
  background-color: #f00 !important; 
  color: #fff !important; 
}

input[type="radio"]:not(:checked) + label {
  background-color: #fff !important; 
  color: #000 !important; 
}


</style>
