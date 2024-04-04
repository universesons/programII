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
      this.isConfirmed =true
    },
    //不会
    showNotUnderstand() {
    },
    //跳过
    skipQuestion() {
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
    },
      //让点击范围变大
    selectOption(option) {
        this.selectedOption = option;
    },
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
        <div v-html="markdown.render(questionDescription)"></div>
      </div>
      <div class="option-box">
        <div class="option"      
        :style="isConfirmed && (selectedOption === 'A' && selectedOption === questionAnswer ? 'background-color: rgb(0, 255, 64)' :
                                  selectedOption === 'A' && selectedOption !== questionAnswer ? 'background-color: red' :
                                  questionAnswer === 'A' ? 'background-color: rgb(0, 255, 64)' :
                                  'background-color: transparent')" 
                                          @click="selectOption('A')">
          <div class="show-btn":style="selectedOption==='A'? 'background-color: #ffffff; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);' : 'background-color:rgb(239, 239, 239)'">A</div>
          <div class="input-btn">
            <input type="radio" id="optionA" name="option" value="A" v-model="selectedOption" >
            <label for="optionA">{{ optionA }}</label>
          </div>
        </div>
        <div class="option"      
        :style="isConfirmed && (selectedOption === 'B' && selectedOption === questionAnswer ? 'background-color: rgb(0, 255, 64)' :
                                  selectedOption === 'B' && selectedOption !== questionAnswer ? 'background-color: red' :
                                  questionAnswer === 'B' ? 'background-color: rgb(0, 255, 64)' :
                                  'background-color: transparent')" 
                                          @click="selectOption('B')">
          <div class="show-btn":style="selectedOption==='B'? 'background-color: #ffffff; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);' : 'background-color:rgb(239, 239, 239)'">B</div>
          <div class="input-btn">
            <input type="radio" id="optionB" name="option" value="B" v-model="selectedOption" >
            <label for="optionB">{{ optionB }}</label>
          </div>
        </div>
        <div class="option"      
        :style="isConfirmed && (selectedOption === 'C' && selectedOption === questionAnswer ? 'background-color: rgb(0, 255, 64)' :
                                  selectedOption === 'C' && selectedOption !== questionAnswer ? 'background-color: red' :
                                  questionAnswer === 'C' ? 'background-color: rgb(0, 255, 64)' :
                                  'background-color: transparent')"  
                                          @click="selectOption('C')">
          <div class="show-btn":style="selectedOption==='C'? 'background-color: #ffffff; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);' : 'background-color:rgb(239, 239, 239)'">C</div>
          <div class="input-btn">
            <input type="radio" id="optionC" name="option" value="C" v-model="selectedOption" >
            <label for="optionC">{{ optionC }}</label>
          </div>
        </div>
        <div class="option"      
        :style="isConfirmed && (selectedOption === 'D' && selectedOption === questionAnswer ? 'background-color: rgb(0, 255, 64)' :
                                  selectedOption === 'D' && selectedOption !== questionAnswer ? 'background-color: red' :
                                  questionAnswer === 'D' ? 'background-color: rgb(0, 255, 64)' :
                                  'background-color: transparent')"  
                                          @click="selectOption('D')">
          <div class="show-btn":style="selectedOption==='D'? 'background-color: #ffffff; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);' : 'background-color:rgb(239, 239, 239)'">D</div>
          <div class="input-btn">
            <input type="radio" id="optionD" name="option" value="D" v-model="selectedOption" >
            <label for="optionD">{{ optionD }}</label>
          </div>
        </div>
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
        <button class="big-btn" @click="confirmQuestion"><i class="bi bi-check-all"></i><br>确认</button>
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
  padding: 0%;
  margin: 0;
}

.header{
  height: 30px;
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
  /* border: 1px solid; */
  margin-left: auto;
  margin-right: auto;
  width: 95%;
  height: 30%;
  border-radius: 20px;
  overflow-y: auto;
  text-indent: 5px;
  font-size: 15px;
  font-family: SimSun;
  padding-left: 5px;
  box-sizing: border-box;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
}
.option-box{
  overflow-y: auto;
  position: relative;
  margin-top: 5px;
  margin-bottom: 5px; 
  /* border: 1px solid; */
  margin-left: auto;
  margin-right: auto;
  border-radius: 20px;
  width: 95%; 
  flex: 1;
  height: 35%;
  background-color: #ffffff;
}
.option{
  min-height: 50px;
  height: auto;
  width: 98%;
  /* border: 1px solid; */
  margin-left: auto;
  margin-right: auto;
  margin-top: 10px;
  border-radius: 10px;
  cursor: pointer;
  padding-top: 5px;
  box-sizing: border-box;
}
input[type="radio"]:checked +label{
  /* background-color: rgb(188, 224, 255); */
  /* color: blue; */
  /* font-size: larger; */
}
.option:hover{
  background-color: rgba(0, 0, 0, 0.1); 
  box-shadow: 0 0 5px rgba(0, 0, 0, 0.2); 
  transition: all 0.3s ease;
}
.show-btn{
  margin-left: 0px;
  margin-bottom: -40px;
  margin-right: 40px;
  width: 40px;
  height: 40px;
  /* border: 1px solid; */
  border-radius: 10px;
  background-color: rgb(239, 239, 239);
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 20px;
  /* cursor: pointer; */
}
.input-btn{
 margin-left: 40px; 
 margin-top: 10px ;
 display: flex;
 align-items: center;
 font-size: 15px;
 cursor: pointer;
 /* border: 1px solid; */
}
input[type="radio"] {
  -webkit-appearance: none;
  -moz-appearance: none;
  appearance: none;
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
  /* border:1px solid */
}

.stars {
    unicode-bidi: bidi-override;
    direction: ltr;
}
.star {
    display: inline-block;
    cursor: pointer;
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
