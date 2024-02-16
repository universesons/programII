<template>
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
</template> 
<style scoped>
.main-container{
    display: flex;
    flex-direction: column;
    width: 97vw; 
    height: 97vh; 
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
import * as utils from "../../../utils/utils.js"
export default{
    data(){
        return{
            messages: [],
            userInput: ''
        }
    },
    methods:{
        createNewChatBox() {
            this.messages.push({ content: this.userInput, type: 'user-message' });
            this.userInput = '';
            let botReply = '你好';  
            this.messages.push({ content: botReply, type: 'bot-message' });
            this.$nextTick(() => {
            const container = document.querySelector('.contact-container');
            container.scrollTop = container.scrollHeight;
        });
        }
    }

}
</script>