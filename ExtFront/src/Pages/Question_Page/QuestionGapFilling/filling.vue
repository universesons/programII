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
      showRatingPanel: false, //控制评价面板的显示与隐藏
      rating:0, //用户评价的星级
      options:{},
      questionStem:'填空',
      questionAnswer:'答案',
      questionAnalysis:'解析',
      isShowAnswer:false,
      receivedObject:'null',
      modelAnalysis:'无',
      items:[],
      inputs: [],
      questionParts: [],
      markdown: new MarkdownIt()  
                    .use(MarkdownItAbbr)
                    .use(MarkdownItAnchor)
                    .use(MarkdownItFootnote)
                    .use(MarkdownItHighlightjs)
                    .use(MarkdownItSub)
                    .use(MarkdownItSup)
                    .use(MarkdownItTasklists)
                    .use(MarkdownItTOC) 
    };
  },
  methods: {
    showAnswer(){
      this.isShowAnswer = !this.isShowAnswer
    },
    gotoPage(page_url){
        window.location.href = page_url;
    },
    createItems() {
      // let parts = this.questionStem.split('_');
      // this.inputs = new Array(parts.length - 1).fill('');
      // this.questionStem = parts.map((part, index) => {
      //     if (index < parts.length - 1) {
      //         return `${part}<input type="text" style="width:40px" v-model="inputs[${index}]">`;
      //     } else {
      //         return part;
      //     }
      // }).join('');
      this.questionParts = this.questionStem.split('_');
      this.inputs = new Array(this.questionParts.length - 1).fill('');
    },
    ReceiveQuestion(QuestionId){
      apis.getTextMessage(QuestionId).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
        this.createItems()
        // this.parseStem()
      })
    },
    toggleRatiingPanel(){
      this.showRatingPanel =!this.showRatingPanel;
    },
    rate() {
        this.showRatingPanel = false; // 点击提交后隐藏评价面板
        apis.rating(this.contentId,this.rating).then(
          alert("你的评价是："+ this.rating)
        ).catch(
          error=>{console.error(error)}
        )
    },
    parseStem(){
      console.log("进入parse函数")
      // this.questionStem =this.questionStem.replace('_','<div>')
      // this.questionStem =this.questionStem.replaceAll('_','<div class="gap" style="background:#66ccff;border:1px solid;height:20px;width:40px;display:inline-block;display:relative;box-sizing: border-box;margin:0;padding:0"><input type="text" style="height:100% width:100%"></div>')
      this.questionStem =this.questionStem.replaceAll('<gap>','<input type="text" style="width:40px ">')
      console.log(this.questionStem)
        console.log("执行完了")
    },
    updateValue(index, value) {
      this.items[index].value = value
    },
    testttt(){
      apis.qTest(10).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
      })
    },
    postUserAnswer(){
      if(this.inputs && this.questionStem != '填空'){
          apis.postAnswer_GLM(this.questionStem,this.inputs,this.questionAnswer).then(data=>{
            this.modelAnalysis = data.assistant
          console.log("success")
        }).catch(error=>{
          console.error(error)})
        }
    }
  },
  created(){

  },
  mounted() {
    chrome.storage.onChanged.addListener(this.updateContent)
    let param = JSON.parse(localStorage.getItem('contentId')).contentId
    this.contentId = param.id
    this.ReceiveQuestion(this.contentId)
  },
};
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
        <!-- <div v-html="markdown.render(questionStem)"></div> -->
        <!-- <div v-html="questionStem"></div> -->
        <!-- <div class="">题目：</div> -->
        <div>
            <template v-for="(part, index) in questionParts">
                <span v-html="part"></span>
                <input v-if="index < questionParts.length - 1" type="text" style="width:40px;border-radius: 5px;border-color: aqua;" v-model="inputs[index]">
            </template>
        </div>
      </div>
    </div>
    <!-- <div class="reply-box">
      <textarea class="reply" placeholder="请输入您的答案……"></textarea>
    </div> -->
    <div class="answer-box" v-if="isShowAnswer===true">
      <div class="answer">
        <div v-html="markdown.render(questionAnswer)"></div>
      </div>
    </div>
    <div class="analysis-box" v-if="isShowAnswer===true">
      <div class="analysis">
        <div>模型分析结果:</div>
          <div v-html="markdown.render(modelAnalysis)" style="color: aqua;"></div>
        <!-- {{ modelAnalysis }} -->
        <div>标准答案:</div>
          <div v-html="markdown.render(questionAnalysis)"></div>
      </div>
    </div>
    <div v-if="showRatingPanel" id="ratingPanel">
        <p style="font-size: 15px; font-weight: 600;">请评价：</p>
        <!-- <div class="stars" id="stars">
            <span v-for="i in 5" class="star" @click="rate(i)">&#9733;</span>
        </div> -->
        <input type="range" min="0" max="5" step="1" v-model="rating" @mousemove="hoverRating">
            
            <p>你的评分: {{ rating }}</p>
            <button @click="rate">提交</button>
    </div>
    <div class="footer">
      <div class="small-btn-box">
        <button class="small-btn" @click="toggleRatiingPanel"><i class="bi bi-star-fill" style="color: rgb(240, 210, 51);"></i><br>评价</button>
      </div>
      <div class="small-btn-box">
        <button class="small-btn" @click="showAnswer"><i class="bi bi-eye"></i><br>查看答案</button>
      </div>
      <div class="big-btn-box">
        <button class="big-btn" @click="postUserAnswer"><i class="bi bi-check-all"></i><br>确认</button>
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
  /* border: 1px solid; */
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
  flex-direction: column;
  width: 100%;
  height: 350px;
  flex: 1;
}
.stem{
  padding-top: 10px;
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
.reply-box {  
  height: 50px;
  position: relative;  
  margin-top: 10px;  
  margin-bottom: 10px;  
  border: 1px solid #ccc;  
  margin-left: auto;  
  margin-right: auto;  
  border-radius: 10px; 
  width: 90%;  
  padding: 10px;  
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1); 
}  
  
.reply { 
  /* background-color: #6db3fe; */
  height: 60%;
  width: 95%; 
  border: none;  
  resize: none;  
  outline: none;  
  font-family: inherit;  
  font-size: 16px;  
  line-height: 1.5; 
  padding: 10px; 
  color: #333;   
  transition: border-color 0.3s ease; 
}  
  
.reply:focus {  
  border-bottom: 2px solid #6db3fe;   
}  
  
.reply::placeholder {  
  color: #999;  
  font-style: italic;  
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
  bottom: 0;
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
/* .gap{
  height: 20px;
  width: 40px;
  background-color: #6db3fe;
  border: 1px solid;
} */
</style>
