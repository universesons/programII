<script>
export default{
    data(){
        return{
            view:'log',
            log:'log',
            analysis:'analysis'
        }
    },
    methods:{

    },
    computed:{
        view(){
            return this.isSidebarOpen? '250px':'0'
        }
    },
    watch:{
        view(){

        }
    }
}
</script>
<template>
<div class="panel">
    <div class="btn-box">
        <button class="buttons" @click="this.view = 'log'">输出日志</button>
        <button class="buttons" @click="this.view = 'analysis'">日志分析</button>
    </div>
    <div class="log-content">
        <div class="log" v-if="this.view ==='log'">
            {{ log }}
        </div>
        <div class="analysis" v-else-if="this.view === 'analysis'">
            {{ analysis }}
        </div>
    </div>
</div>
</template>
  
<style scoped>
.panel{
    /* border: 1px solid; */
    width: 100%;
    height: 200px;
    display: flex;
    flex-direction: column;
    border-radius: 2px;
}
.btn-box{
    margin: 0px;
    height: 40px;
}
.buttons{
    border: none;
    width: fit-content;
    height: 100%;
    background-color: rgb(red, rgb(201, 203, 201), blue);
    transition: box-shadow 0.3s ease;
}
.buttons:hover{
    color: rgb(6, 53, 206);
}
.buttons:active{
}
.buttons:focus {  
    outline: none; /* Remove default outline */  
    box-shadow: 0 0 0 2px rgba(81, 104, 120, 0.5); /* Blue shadow for focus */  
}  
.log-content{
    background-color: aliceblue;
    font-family: 'Courier New', monospace;
    padding: 10px;
    overflow-y: auto;
    height: 70%;
    bottom: 0;
    flex: 1;
}
</style>
  