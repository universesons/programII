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
      <div class="stem" >
        <div contenteditable="true" v-html="markdown.render(questionStem)"></div>
      </div>
      <div class="answer" v-if="isShowAnswer">
        <div v-html="markdown.render(questionAnswer)"></div>
      </div>
      <div class="analysis" v-if="isShowAnswer">
        <div v-html="markdown.render(questionAnalysis)"></div>
      </div>
    <div>
      <img src="../../../assets/HIT.png" id="logo">
    </div>
    </div>
    <div class="button-container">
      <button class="button" @click="showAnswer">答案</button>
      <button class="button" @click="testttt">测试</button>
      <button class="button">跳过</button>
      <button class="button" @click="CreateNewPage('../../../../HTML/subHTML/CompilerPage.html')">新建</button>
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

export default{
  data(){
    return{
      content:'',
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
    CreateNewPage(page_url) {
      chrome.tabs.create({url: page_url});
    },
    showAnswer(){
      this.isShowAnswer = !this.isShowAnswer
    },
    //根据题目id调取题目
    ReceiveQuestion(QuestionId){
      apis.getTextMessage(QuestionId).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
      })
    },
    testttt(){
      apis.qTest(10).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
        console.log(111)
      })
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
}
</script>
<style scoped>
.container {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 89vh;
}
.header{
  height: 25px;

}
.stem {
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  /* overflow-y: auto;  */
  height: auto; 
  border: 1px solid ;
  overflow-wrap: break-word;
  word-wrap: break-word;
}
.answer{
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  border: 1px solid ;
  overflow-wrap: break-word;

}
.analysis{
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  border: 1px solid ;
  overflow-wrap: break-word;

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
  height: 100%; 
  overflow-y: auto;
  padding-bottom: 120px; 
}
#logo{
  position: absolute;
  top: 10px;
  right: 10px;
  width: 50px; 
}
</style>
