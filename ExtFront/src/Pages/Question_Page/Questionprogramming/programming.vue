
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
      showRatingPanel: false, //控制评价面板的显示与隐藏
      rating:0, //用户评价的星级
      questionStem:'编程题题干(代码填空)',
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
    toggleRatiingPanel(){
      this.showRatingPanel =!this.showRatingPanel;
    },
    rate() {
        alert('You rated ' + this.rating + '.');
        this.showRatingPanel = false; // 点击提交后隐藏评价面板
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
    this.CreateNewPage('../../../../../HTML/subHTML/CompilerPage.html')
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
    <div v-if="showRatingPanel" id="ratingPanel">
        <p style="font-size: 15px; font-weight: 600;">请评价：</p>
        <input type="range" min="0" max="5" step="1" v-model="rating" @mousemove="hoverRating">
            
            <p>Your rating: {{ rating }}</p>
            <button @click="rate">Submit</button>
    </div>
    <div class="footer">
      <div class="small-btn-box">
        <button class="small-btn" @click="CreateNewPage('../../../../../HTML/subHTML/CompilerPage.html')"><i class="bi bi-file-earmark-plus"></i><br>新建</button>
      </div>
      <div class="small-btn-box">
        <button class="small-btn" @click="showAnswer"><i class="bi bi-eye"></i><br>查看答案</button>
      </div>
      <div class="big-btn-box">
        <button class="big-btn"><i class="bi bi-check-all"></i><br>参考代码</button>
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
  /* border: 1px solid; */
}

.header{
  height: 25px;
  width: 100%;
  /* border: 1px solid; */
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
  flex-direction: column;
  /* border: 1px solid; */
  width: 100%;
  height: 50%;
  flex: 1;
}
.stem{
  margin-left: auto;
  margin-right: auto;
  width: 95%;
  height: 98%;
  border-radius: 20px;
  overflow-y: auto;
  text-indent: 5px;
  font-size: 15px;
  font-family: 'SimSun';
  padding-left: 5px;
  box-sizing: border-box;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
}

.answer-box{
  width: 100%;
  height: 10%;
  height: 55px;
}
.answer{
  margin-bottom: 5px;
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
  transition: all 0.3s ease;
}
.big-btn:active{
  background-image: linear-gradient(to left,rgb(115, 211, 255),rgb(28, 156, 236));
  transition: all 0.3s ease;
}
</style>
