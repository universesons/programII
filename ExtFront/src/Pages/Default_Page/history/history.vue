<template>
    <div class="panel">
        <div class=" header">
            <div class="return">
                <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
                    <i class="bi bi-arrow-left-short"></i>
                </button>
            </div>
            <div class="title">历史记录</div>
        </div>
        <div class="body">
            <!-- {{ objects }} -->
            <!-- {{ items }} -->
            <div v-for="item in items" :key="item.id" class="box" @click="handleClick(item.qType, item.id)">
                <!-- <img :src="item.image" alt="item image" class="item-image"/> -->
                <!-- <div>{{ item.id }}</div> -->
                <div class="qType">{{ qtype[item.qType] }}</div>
                <h2 class="item-title">{{ item.title }}</h2>
                <a :href="item.link" class="item-link">{{ item.link }}</a>
            </div>
        </div>
        <div class="footer">
            <button @click="lastPage" class="page-turning-btn"><i class="bi bi-arrow-bar-left"></i></button>
            <input type="text" class="page-number-box" v-model="pageNum" @change="showHistory(pageNum, 5)"
                @input="updatePageNum($event)" @keyup.enter="handleEnterKey">
            <button @click="nextPage" class="page-turning-btn"><i class="bi bi-arrow-bar-right"></i></button>
        </div>
    </div>
</template>
<script>
import * as apis from '../../../api/api.js'

export default {
    data() {
        return {
            items: [
                { id: 1, qType: -1, title: 'Item 1' },
                { id: 2, qType: -1, title: 'Item 2' },
                { id: 3, qType: -1, title: 'Item 3' },
                { id: 4, qType: -1, title: 'Item 4' },
                { id: 5, qType: -1, title: 'Item 5' },
            ],
            objects: {},
            pageNum: 0,
            qtype: {
                0: '选择',
                1: '填空',
                2: '简答',
                3: '编程',
                '': '无',
            }
        }
    },
    methods: {
        updatePageNum(event) {
            const value = event.target.value;
            if (value === '' || !isNaN(value)) {
                this.pageNum = value === '' ? 0 : parseInt(value);
            }
        },
        handleEnterKey() {
            this.showHistory(this.pageNum, 5);
        },
        nextPage() {//好好想想怎么解决
            this.pageNum++
        },
        lastPage() {
            if (this.pageNum > 0) {
                this.pageNum--
            }
        },
        gotoPage(page_url) {
            window.location.href = page_url
        },
        showHistory(page, pageCap = 5) {
            this.pageNum = page;
            apis.getHistory(page, pageCap)
                .then(data => {
                    this.objects = data
                    let length = data.length
                    if (length > 0) {
                        for (let i = 0; i < length; i++) {
                            this.items[i]['id'] = this.objects[i]['id']
                            this.items[i]['qType'] = this.objects[i]['type']
                            this.items[i]['title'] = this.objects[i]['stem']
                        }
                        for (let i = pageCap; i > length; i--) {
                            this.items[i - 1] = {}
                        }
                    }
                    else {
                        this.pageNum -= 1
                    }
                })
                .catch(error => {
                    console.error(error)
                })
        },
        handleClick(qtype, id) {
            localStorage.setItem('contentId', JSON.stringify({ "contentId": { "id": id } }))
            // console.log()
            // console.log(111)
            switch (qtype) {
                case (0):
                    this.gotoPage('../../../../HTML/subHTML/QuestionChoice.html')
                    break
                case (1):
                    this.gotoPage('../../../../HTML/subHTML/QuestionGapFilling.html')
                    break
                case (2):
                    this.gotoPage('../../../../HTML/subHTML/QuestionAnswer.html')
                    break
                case (3):
                    this.gotoPage('../../../../HTML/subHTML/QuestionProgramming.html')
                    break
                default:
                    console.log("错误")
                    break
            }
        }

    },
    watch: {
        pageNum(newValue, oldValue) {
            this.showHistory(newValue, 5)
        }
    },
    mounted() {
        this.showHistory(this.pageNum)
    }
}
</script>
<style scoped>
.panel {
    /* border: 1px solid; */
    width: 100%;
    /* height: auto; */
    /* height: 97vh; */
    background-color: white;
    border-radius: 20px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.header {
    width: 92%;
    height: 75px;
    margin: auto;
    border-bottom: 1px solid rgba(173, 173, 173, 0.1);
}

.return {
    margin-top: 5px;
    margin-left: 5px;
    border: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    width: 25px;
    height: 25px;
    font-size: 30px;
    color: #969ba3;
    background-color: transparent;
    cursor: pointer;
    transition: all 0.3s;
}

.return:hover {
    color: #000000;
    transform: scale(1.2);
    cursor: pointer;

}

.bi-arrow-left-short {
    font-size: 25px;
}

.title {
    box-sizing: border-box;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    /* border-bottom: 0.5px black; */
}

.body {
    /* border: 1px solid #0a0b0b; */
    margin-top: 20px;
}

.qType {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 5px;
    margin-bottom: 5px;
    background-color: #f0f0f0;
    font-size: 14px;
    font-weight: bold;
}

.box {
    width: 92%;
    padding: 10px;
    height: 76px;
    border-radius: 10px;
    margin: auto;
    margin-bottom: 10px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
    cursor: pointer;
}

.box:hover {
    /* background-color: #d6d6d6;
    transform: scale(1.05);
    cursor: pointer; */
    background-color: #f0f0f0;
    transform: translateY(-3px);
}

.item-image {
    width: 100%;
    height: auto;
}

.item-title {
    font-size: 16px;
    margin: 10px 0;
    margin-top: 10px;
    font-size: large;
    margin: 20px;
}

.item-link {
    font-size: 14px;
    color: blue;
    text-decoration: none;
}

.footer {
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: 18px;
    margin-bottom: 2px;
}

.footer>* {
    margin: 0;
    padding: 0;
    cursor: pointer;
}

.page-number-box {
    /* width: 30px;
    text-align: center;
    border: none; */
    width: 50px;
    height: 30px;
    text-align: center;
    border: 1px solid rgba(0, 0, 0, 0.1);
    border-radius: 12px;
    margin: 7px 5px;
}

.page-turning-btn {
    background-color: transparent;
    border: none;
}

.page-turning-btn:hover {
    color: blue;
}

.item-title {
    /* width: 200px;  */
    overflow: hidden;
    white-space: nowrap;
    text-overflow: ellipsis;
    font-size: 18px;
    margin-bottom: 5px;
}

@media screen and (max-width: 768px) {
    .panel {
        width: 100%;
    }
}
</style>