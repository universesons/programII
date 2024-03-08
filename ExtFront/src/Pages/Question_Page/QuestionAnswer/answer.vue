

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
      reply: '', 
      questionStem:'题干部分测试',
      questionAnswer:'答案',
      questionAnalysis:'解析',
      isShowAnswer:false,
      receivedObject:'null',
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
  methods:{
    gotoPage(page_url){
        window.location.href = page_url;
    },
    showAnswer(){
      this.isShowAnswer = !this.isShowAnswer
    },
    ReceiveQuestion(QuestionId){
      apis.getTextMessage(QuestionId).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
      })
    },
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
    }
  },
  mounted() {
    chrome.storage.onChanged.addListener(this.updateContent)
    // this.ReceiveQuestion(34)// 测试用34
    // this.parseStem()
    // this.testttt()
    let param = JSON.parse(localStorage.getItem('contentId')).contentId
    this.contentId = param.id
    this.ReceiveQuestion(this.contentId)
  },
  updated(){

  },
}
</script>
<template>
  <div class="container">
    <div class="header">
      <div class="return">
        <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
          <i class="bi bi-arrow-left-short"></i>
        </button>
      </div>
    </div>
    <div class="stem-box" >
      <div class="stem">
        <div v-html="markdown.render(questionStem)"></div>
      </div>
    </div>
    <div class="reply-box">
      <div class="reply"></div>
    </div>
    <div class="answer-box" v-if="isShowAnswer===true">
      <div class="answer">
        <div v-html="markdown.render(questionAnswer)"></div>
      </div>
    </div>
    <div class="analysis-box" v-if="isShowAnswer===true">
      <div class="analysis">
        <div v-html="markdown.render(questionAnalysis)"></div>
      </div>
    </div>
    <div class="footer">
      <div class="small-btn-box">
        <button class="small-btn"></button>
      </div>
      <div class="small-btn-box">
        <button class="small-btn" @click="showAnswer">查看答案</button>
      </div>
      <div class="big-btn-box">
        <button class="big-btn"></button>
      </div>
    </div>
  </div>
</template>
<style scoped>

.container {
  position: relative;
  height: 97vh;
  display: flex;
  flex-direction: column;
  /* padding-bottom: 100px;  */
  border: 1px solid;
  background-color: aqua;
}

.header{
  height: 25px;
  width: 100%;
  /* border: 1px solid; */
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
.stem-box{
  position: relative;
  display: flex;
  flex-direction: column;
  /* border: 1px solid; */
  width: 100%;
  height: 50%;
  flex: 1;
}
.stem{
  border: 1px solid;
  margin-left: auto;
  margin-right: auto;
  width: 90%;
  height: 95%;
  border-radius: 20px;
  overflow-y: auto;
  text-indent: 20px;
  font-size: 15px;
  font-family: SimSun;
  padding-left: 10px;
  box-sizing: border-box;
}
.reply-box{
  overflow-y: auto;
  position: relative;
  margin-top: 5px;
  margin-bottom: 5px;
  border: 1px solid;
  margin-left: auto;
  margin-right: auto;
  border-radius: 20px;
  width: 90%;
  flex: 1;
}
.answer-box{
  /* border: 1px solid; */
  width: 100%;
  height: 10%;
  
}
.answer{
  margin-bottom: 5px;
  border: 1px solid;
  width: 90%;
  height: 90%;
  margin-left: auto;
  margin-right: auto;
  border-radius: 20px;
  overflow-y: auto;
  text-indent: 20px;
  font-size: 15px;
  font-family: SimSun;
  padding-left: 10px;
  box-sizing: border-box;
}
.analysis-box{
  /* border: 1px solid; */
  width: 100%;
  height: 20%;
}
.analysis{
  margin-bottom: 5px;
  border: 1px solid;
  width: 90%;
  height: 97%;
  margin-left: auto;
  margin-right: auto;
  border-radius: 20px;
  overflow-y: auto;
  text-indent: 20px;
  font-size: 15px;
  font-family: SimSun;
  padding-left: 10px;
  box-sizing: border-box;
}
.footer{
  position: relative;
  display: flex;
  border-top: 1px solid;
  width: 100%;
  height: 10%;
}
.small-btn{
  height: 100%;
  width: 100%;
}
.small-btn-box{
  height: 60%;
  width: 20%;
  border: 1px solid;
  margin: 12px;
  margin-left: 10px;
}
.big-btn{
  height: 100%;
  width: 100%;
}
.big-btn-box{
  position: absolute;
  margin: 12px;
  height: 60%;
  width: 40%;
  border: 1px solid;
  margin-left: 10px;
  right: 0;
}
</style>
