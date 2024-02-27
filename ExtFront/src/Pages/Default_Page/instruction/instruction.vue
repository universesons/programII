<template>
    <div class="panel">
        <div class="header">
            <div class="return">
                <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
                <i class="bi bi-arrow-left-short"></i>
                </button>
            </div>
        </div>
        <div class="main-container">
            <div class="contact-container">
                <div class="chat-container">
                <div class="user-message">
                    user-message
                </div>
                <div class="bot-message">
                    bot-message
                </div>
                    <div v-for="message in messages" :class="message.type">{{ message.content }}</div>
                </div>
            </div>
            <div class="interact-container">
                <div class="input-container">
                    <input type="text" class="input-message" v-model="userInput" placeholder="输入你的消息...">
                </div>
                <div class="button-container">
                    <button class="btn send-button" @click="createNewChatBox"><i class="fa fa-paper-plane"></i></button>
                </div>
            </div>
        </div>
    </div>
</template> 
<style scoped>

.panel {
  background-color: transparent;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 96vh;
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
.bi-arrow-left-short{
  font-size: 25px;
}
.main-container{
    display: flex;
    flex-direction: column;
    width: 100%; 
    height: 97%; 
    /* border: 1px solid; */

    /* margin: -20px; */
    
}
.contact-container{
    overflow-y: auto;
    display: flex;
    width: 100%; 
    height: 90%; 
}
.chat-container {
    flex-direction: column;
    background-color: #fff;
    display: flex;
    align-items: center;
}
.bot-message {
    background-color: #eee;
    align-self: flex-start;
    margin: 10px;
    font-size: 20px;
    border-radius: 15px;
    padding: 10px 20px;
}
.user-message {
    background-color: #0084ff;
    color: #fff;
    align-self: flex-start;
    margin: 10px;
    font-size: 20px;
    border-radius: 15px;
    padding: 10px 20px;
}
.interact-container{
    display: flex;
    width: 100%; 
    height: 10%; 
    margin-bottom: -20px;
}
.input-container{
    display: flex;
    width: 80%; 
}
.input-message{
    width: 100%;
}
.button-container{
    display: flex;
    width: 20%; 
}
.send-button{
    width: 100%;
}
</style>
    

<script>
import { chatWithModel } from '../../../api/api'
export default{
    data(){
        return{
            messages: [],
            userInput: ''
        }
    },
    methods:{
        createNewChatBox() {
            let userInput = this.userInput;
            this.messages.push({ content: userInput, type: 'user-message' })
            this.userInput = ''
            
            chatWithModel(userInput).then(data =>{
                let botReply = data.assistant
                this.messages.push({ content: botReply, type: 'bot-message' })
                this.$nextTick(() => {
                    const container = document.querySelector('.contact-container')
                    container.scrollTop = container.scrollHeight;
                })
            }).catch(error=>console.error(error))
        },

        gotoPage(page_url){
            window.location.href = page_url;
        },
        
    }

}
</script>