<template>
    <div class="panel">
        <div class="header">
            <div class="return">
                <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
                    <i class="bi bi-arrow-left-short"></i>
                </button>
            </div>
        </div>
      <div class="body">
        <!-- {{ objects }} -->
        <!-- {{ items }} -->
        <div v-for="item in items" :key="item.id" class="box" @click="handleClick(item.qType,item.id)">
            <!-- <img :src="item.image" alt="item image" class="item-image"/> -->
            <div>{{ item.id }}</div>
            <div>type:{{ qtype[item.qType] }}</div>
            <h2 class="item-title">{{ item.title }}</h2>
            <a :href="item.link" class="item-link">{{ item.link }}</a>
        </div>
      </div>
      <div class="footer">
        <button @click="lastPage">上一页</button>
        <button @click="nextPage">下一页</button>
      </div>
    </div>
</template>
<script>
import * as apis from '../../../api/api.js'

export default{
    data(){
        return{
            items : [  
                { id: 1, qType: -1,title: 'Item 1' },
                { id: 2, qType: -1,title: 'Item 2' },
                { id: 3, qType: -1,title: 'Item 3' },
                { id: 4, qType: -1,title: 'Item 4' },
            ],
            objects:{},
            pageNum:0,
            qtype: {
                0: '选择',
                1: '填空',
                2: '简答',
                3: '编程',
                '': '无',
            }
        }
    },
    methods:{
        nextPage(){//好好想想怎么解决
            this.pageNum++
        },
        lastPage(){
            if(this.pageNum>0){
                this.pageNum--
            }
        },
        gotoPage(page_url){
            window.location.href = page_url
        },
        showHistory(page, pageCap = 4) {
            apis.getHistory(page, pageCap)
                .then(data => {
                this.objects = data
                let length = data.length
                if(length>0){
                    for(let i = 0;i<length;i++){
                        this.items[i]['id'] = this.objects[i]['id']
                        this.items[i]['qType'] = this.objects[i]['type']
                        this.items[i]['title'] = this.objects[i]['stem']
                    }
                    for(let i = pageCap;i>length;i--){
                        this.items[i-1] = {}
                    }
                }
                else{
                    this.pageNum-=1
                }
            })
                .catch(error => {
                console.error(error)
            })
        },
        handleClick(qtype,id){
            localStorage.setItem('contentId', JSON.stringify({"contentId":{"id":id}}))
            // console.log()
            // console.log(111)
            switch(qtype){
                case(0):
                this.gotoPage('../../../../HTML/subHTML/QuestionChoice.html')
                break
                case(1):
                this.gotoPage('../../../../HTML/subHTML/QuestionGapFilling.html')
                break
                case(2):
                this.gotoPage('../../../../HTML/subHTML/QuestionAnswer.html')
                break
                case(3):
                this.gotoPage('../../../../HTML/subHTML/QuestionProgramming.html')
                break
                default:
                console.log("错误")
                break
          }
        }
        
    },
    watch:{
        pageNum(newValue,oldValue){
            this.showHistory(newValue,4)
        }
    },
    mounted(){
        this.showHistory(this.pageNum)
    }
}
</script>
<style scoped>
.panel{
    border: 1px solid #66ccff;
    width: auto;
    height: 97vh;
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
.body{
    border: 1px solid #0a0b0b;
}
.box{
    border: 1px solid #a91365;
    width: 100%;
    height: 20vh;
}
.item-image {
 width: 100%;
 height: auto;
}

.item-title {
 font-size: 16px;
 margin: 10px 0;
}

.item-link {
 font-size: 14px;
 color: blue;
 text-decoration: none;
}
.footer{
    border: 1px solid #09de62;
    width: 100%;
    height: 6vh;
}

.item-title {
  /* width: 200px;  */
  overflow: hidden; 
  white-space: nowrap; 
  text-overflow: ellipsis;
}

</style>