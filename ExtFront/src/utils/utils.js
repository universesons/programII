// 跳转到新页面
const GotoPage = (page_url)=>{
    indow.location.href = page_url
}
import {getTextMessage,listQuestionInUrl,recordQuestion,getQuestion} from '../api/api.js'
//接收题目数据
const ReceiveQuestion = (receivedData = null,id = -1) =>{
    getTextMessage(id).then(data => {
        receivedData = data
      }).catch(error => {
        console.error(error)
      })
}
