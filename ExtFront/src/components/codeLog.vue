<script>
import { watchEffect, ref } from 'vue'
export default{
    setup(props){
        const log = ref('log');
        const analysis = ref('analysis');

        watchEffect(() => {
            if (props.codeLog) {
                log.value = props.codeLog
            }
        })

        return {
            log,
            analysis
        }
    },
    data(){
        return{
            view:'log',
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

    },
    props:['codeLog'],
}
</script>

<template>
<div class="panel">
    <div class="btn-box">
        <button class="buttons" @click="this.view = 'log'" style="font-weight: 530;"><i class="bi bi-calendar-check"></i>输出日志</button>
        <button class="buttons" @click="this.view = 'analysis'" style="font-weight: 500;"><i class="bi bi-filetype-ai"></i>日志分析</button>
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
    height: 350px;
    display: flex;
    flex-direction: column;
    border-radius: 10px;
    margin-top: 8px;
}
.btn-box{
    margin: 0px;
    height: 48px;
    padding-bottom: 3px;
    background-color: rgb(245, 245, 245);
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.15); 
}
.buttons{
    border: none;
    margin: 1px;
    border-radius: 3px;
    width: fit-content;
    height: 100%;
    background-color: rgb(245,245,245);
    transition: box-shadow 0.3s ease;
}
.buttons:hover{
    color: rgb(6, 53, 206);
    transition: 0.2s ease;
}
.buttons:focus {  
    outline: none; /* Remove default outline */  
    box-shadow: 0 0 0 1px rgba(81, 104, 120, 0.5); /* Blue shadow for focus */  
}  
.log-content{
    background-color: rgb(255, 255, 255);
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.15); 
    /* font-family: 'Courier New', monospace; */
    /* margin-top: 3px; */
    padding: 10px;
    overflow-y: auto;
    height: 70%;
    bottom: 0;
    flex: 1;
    border-radius: 5px;
    font-size: 15px;
}
.bi{
    margin-right: 4px;
    font-size: 20px;
    color:green;
}
</style>
  