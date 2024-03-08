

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
      <textarea class="reply" placeholder="请输入您的答案……"></textarea>
    </div>
    <div class="answer-box" v-if="isShowAnswer===false">
      <div class="answer">
        <div v-html="markdown.render(questionAnswer)"></div>
      </div>
    </div>
    <div class="analysis-box" v-if="isShowAnswer===false">
      <div class="analysis">
        <div v-html="markdown.render(questionAnalysis)"></div>
      </div>
    </div>
    <div class="footer">
      <div class="small-btn-box">
        <button class="small-btn"><i class="bi bi-skip-end-circle"></i><br>跳过</button>
      </div>
      <div class="small-btn-box">
        <button class="small-btn" @click="showAnswer"><i class="bi bi-eye"></i><br>查看答案</button>
      </div>
      <div class="big-btn-box">
        <button class="big-btn"><i class="bi bi-check-all"></i><br>确认</button>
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
  border: 1px solid;
}

.header{
  height: 25px;
  width: 100%;
}
.return{
    margin-top: 4px;
    margin-left: 4px;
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
  padding: 8px 0px;
  background-color: #feffff;
  flex-direction: column;
  width: 100%;
  height: 50%;
  flex: 1;
}
.stem{
  margin-left: auto;
  margin-right: auto;
  width: 95%;
  height: 100%;
  border-radius: 20px;
  overflow-y: auto;
  text-indent: 5px;
  font-size: 15px;
  font-family: SimSun;
  padding-left: 5px;
  box-sizing: border-box;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
}
/* .reply-box {  
  overflow-y: auto;  
  position: relative;  
  margin-top: 5px;  
  margin-bottom: 5px;   
  margin-left: auto;  
  margin-right: auto;  
  border-radius: 20px;  
  width: 95%;  
  flex: 1;  
  padding: 10px; 
  box-sizing: border-box; 
}  
  
.reply {  
  width: 100%;  
  border: none;   
  resize: none; 
  outline: none; 
  font-family: inherit; 
  font-size: inherit;  
  padding: 3px;   
} */
.reply-box {  
  overflow-y: auto;  
  position: relative;  
  margin-top: 10px;  
  margin-bottom: 10px;  
  border: 1px solid #ccc; /* 使用浅灰色边框 */  
  margin-left: auto;  
  margin-right: auto;  
  border-radius: 10px; /* 稍微减少圆角大小 */  
  width: 90%;  
  flex: 1;  
  padding: 10px; /* 添加一些内边距 */  
  background-color: #fff; /* 设置背景颜色为白色 */  
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1); /* 添加阴影增加立体感 */  
}  
  
.reply { 
  height: 85%;
  width: 95%; 
  border: none;  
  resize: none;  
  outline: none;  
  font-family: inherit;  
  font-size: 16px; /* 设置字体大小 */  
  line-height: 1.5; /* 设置行高 */  
  padding: 10px; /* 为文本内容添加内边距 */  
  color: #333; /* 设置文本颜色 */  
  transition: border-color 0.3s ease; /* 过渡效果，使边框颜色变化更平滑 */  
}  
  
.reply:focus {  
  border-bottom: 2px solid #6db3fe; /* 聚焦时添加底部边框，突出显示 */  
}  
  
.reply::placeholder {  
  color: #999; /* 设置占位符颜色 */  
  font-style: italic; /* 设置占位符字体样式 */  
}
.answer-box{
  /* border: 1px solid; */
  width: 100%;
  height: 10%;
  height: 55px;
}
.answer{
  margin-bottom: 5px;
  /* border: 1px solid; */
  width: 95%;
  height: 90%;
  margin-top: 2px;
  margin-left: auto;
  margin-right: auto;
  border-radius: 20px;
  overflow-y: auto;
  text-indent: 5px;
  font-size: 15px;
  font-family: SimSun;
  padding-left: 5px;
  box-sizing: border-box;
  box-shadow: inset 0 0 5px rgba(0, 0, 0, 0.2);
}
.analysis-box{
  width: 100%;
  height:25%;
}
.analysis{
  margin-bottom: 5px;
  width: 95%;
  height: 97%;
  margin-left: auto;
  margin-right: auto;
  border-radius: 20px;
  overflow-y: auto;
  text-indent: 5px;
  font-size: 15px;
  font-family: SimSun;
  padding-left: 5px;
  box-sizing: border-box;
  box-shadow: inset 0 0 5px rgba(0, 0, 0, 0.15);
}
.footer{
  position: relative;
  display: flex;
  width: 100%;
  height: 10%;
}
.small-btn{
  border-radius: 15px;
  border: none;
  height: 100%;
  width: 100%;
  color: #717171;
  background-color: #ffffff;
}
.small-btn-box{
  height: 60%;
  width: 20%;
  margin: 12px;
  margin-left: 10px;
}
.big-btn{
  height: 100%;
  width: 100%;
  border: none;
  color: #ffffff;
  font-weight: 600;
  font-size: larger;
  border-radius: 50px / 100%;
  background-image: linear-gradient(to right,rgb(115, 211, 255),rgb(28, 156, 236));
  
}
.big-btn-box{
  position: absolute;
  margin: 12px;
  height: 60%;
  width: 40%;
  margin-left: 10px;
  right: 0;
}
.bi{
  font-size: 20px;
}
.small-btn:hover{
  background-color: #dfdfdf;
  cursor: pointer;
  color: #000000;
  transition: 0.3s ease;
}
.big-btn:hover{
  cursor: pointer;
  background-image: linear-gradient(to right, rgb(155, 231, 255), rgb(68, 186, 256));
  transition:0.3s ease;
}
.big-btn:active{
  background-image: linear-gradient(to left,rgb(115, 211, 255),rgb(28, 156, 236));
  transition: 0.3s ease;
}
</style>
