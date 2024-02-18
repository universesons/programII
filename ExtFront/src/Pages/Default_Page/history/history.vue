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
        <div v-for="item in items" :key="item.id" class="box" @click="handleClick(item)">
            <img :src="item.image" alt="item image" class="item-image"/>
            <h2 class="item-title">{{ item.title }}</h2>
            <a :href="item.link" class="item-link">{{ item.link }}</a>
        </div>
      </div>
      <div class="footer">
        <button @click="nextPage">下一页</button>
      </div>
    </div>
</template>
<script>
export default{
    data(){
        return{
            items : [  
                { id: 1, title: 'Item 1' },
                { id: 2, title: 'Item 2' },
                { id: 3, title: 'Item 3' },
                { id: 4, title: 'Item 4' },
            ],
            // coefficient:0,//翻页乘以系数
        }
    },
    methods:{
        nextPage(){//好好想想怎么解决
            
        },
        gotoPage(page_url){
            window.location.href = page_url
        },
    },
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
</style>