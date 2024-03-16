<script>
    import { postUrlTextMessage, postUrlVideoMessage, isMarkedUrl, getPreInstallQuestions, postImgMessage, chatWithModel } from '../../../api/api.js'
    export default {
        data() {
            return {
                content: '',// 用户选取内容
                currentUrl: '',// 当前阅读页面的url
                contentId: -1,// 发送数据的Id
                receivedData: null,// 收到的数据
                // isSidebarOpen:false,// sidebar状态
                isEditable: true,//是否可编辑
                videoTime: 0,//视频播放时间
                scrollPostion: 0,//滚动条位置
                qType: 0,// 题目类型
                qTypeTmp: '0',//默认为选择
                read_mode: true,//true为文本，false为视频
                qNum: 0,// 题目数量
                qList: {},
                positionList_scroll: [],//滚动条位置列表
                qStemList: [],
                qAnsList: [],
                qAnalysisList: [],
                qTypeList: [],
                startTime: {
                    hour: '00',
                    minute: '00',
                    second: '00',
                    to_second: 0
                },
                endTime: {
                    hour: '00',
                    minute: '00',
                    second: '00',
                    to_second: 0
                },
                qId: 0,
                nextPosition: -10000,
                showMode: "question",//页面内路由使用，分question,chat和preinstall
                messages: [],//对话使用列表
                model: "活字3",//使用模型
                //如下两个是测试用的，用完即删除
                text: '',
                image: null,
                selectedFile: null
            }
        },
        methods: {
            //新建页面（浏览器中页面）
            CreateNewPage(page_url) {
                chrome.tabs.create({ url: page_url })
            },
            //跳转页面（side中页面）
            gotoPage(page_url) {
                window.location.href = page_url
            },
            //用户选取数据
            updateContent(changes, namespace) {
                for (let key in changes) {
                    if (key === 'content') {
                        let storageChange = changes[key]
                        this.content = storageChange.newValue
                    }
                }
            },
            //接收数据（根据id从数据库中抽取数据）
            // receiveData(id){
            //   getTextMessage(id)
            //     .then(data=>{
            //       this.receivedData = data
            //     })
            //     .catch(error=>console.error(error))
            // },
            //是否是标记过的页面，返回标记过的题目数量
            isMarkedPages() {
                isMarkedUrl(this.currentUrl).then(data => {
                    this.qNum = data.qNum
                }).catch(error => {
                    console.error(error)
                })
            },
            isMarkedPages_async() {
                return isMarkedUrl(this.currentUrl).then(data => {
                    this.qNum = data.qNum
                }).catch(error => {
                    console.error(error)
                })
            },
            // 预生成题目的调用(根据url)(同步版本)
            getPreQuestionsByUrl() {
                getPreInstallQuestions(this.currentUrl).then(data => {
                    this.qList = data
                }).catch(error => {
                    console.error(error)
                })
            },
            // 预生成题目的调用(根据url)(异步版本)
            getPreQuestionsByUrl_async() {
                // 带then的本身已经是异步函数,不用加async,但要加返回值
                return getPreInstallQuestions(this.currentUrl).then(data => {
                    this.qList = data
                }).catch(error => {
                    console.error(error)
                })
            },
            //生成选择题
            async generateChoiceQuestion() {
                this.qType = 0
                if (this.read_mode == true) {
                    if (this.currentUrl && this.content) {
                        this.contentId = await postUrlTextMessage(this.currentUrl, this.content, this.qType)
                        localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                    }
                }
                else if (this.read_mode == false) {
                    this.startTime.to_second = this.calculateToSeconds(this.startTime.hour, this.startTime.minute, this.startTime.second)
                    this.endTime.to_second = this.calculateToSeconds(this.endTime.hour, this.endTime.minute, this.endTime.second)
                    if ((this.endTime.to_second >= this.startTime.to_second) && this.currentUrl) {
                        this.contentId = await postUrlVideoMessage(this.currentUrl, this.startTime.to_second, this.endTime.to_second, this.qType)
                        localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                    }
                }
                localStorage.setItem('contentId', JSON.stringify({ "contentId": this.contentId }))
                this.gotoPage('../../../../HTML/subHTML/QuestionChoice.html')
            },
            // 生成填空题
            async generateGapFillingQuestion() {
                this.qType = 1
                if (this.read_mode == true) {
                    if (this.currentUrl && this.content) {
                        this.contentId = await postUrlTextMessage(this.currentUrl, this.content, this.qType)
                        localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                    }
                }
                else if (this.read_mode == false) {
                    this.startTime.to_second = this.calculateToSeconds(this.startTime.hour, this.startTime.minute, this.startTime.second)
                    this.endTime.to_second = this.calculateToSeconds(this.endTime.hour, this.endTime.minute, this.endTime.second)
                    if ((this.endTime.to_second >= this.startTime.to_second) && this.currentUrl) {
                        this.contentId = await postUrlVideoMessage(this.currentUrl, this.startTime.to_second, this.endTime.to_second, this.qType)
                        localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                    }
                }
                localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                this.gotoPage('../../../../HTML/subHTML/QuestionGapFilling.html')
            },
            //生成简答题
            async generateShortAnswerQuestion() {
                this.qType = 2
                if (this.read_mode == true) {
                    if (this.currentUrl && this.content) {
                        this.contentId = await postUrlTextMessage(this.currentUrl, this.content, this.qType)
                        localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                    }
                }
                else if (this.read_mode == false) {
                    this.startTime.to_second = this.calculateToSeconds(this.startTime.hour, this.startTime.minute, this.startTime.second)
                    this.endTime.to_second = this.calculateToSeconds(this.endTime.hour, this.endTime.minute, this.endTime.second)
                    if ((this.endTime.to_second >= this.startTime.to_second) && this.currentUrl) {
                        this.contentId = await postUrlVideoMessage(this.currentUrl, this.startTime.to_second, this.endTime.to_second, this.qType)
                        localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                    }
                }
                localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                this.gotoPage('../../../../HTML/subHTML/QuestionAnswer.html')
            },
            //生成编程题
            async generateProgrammingQuestion() {
                this.qType = 3
                if (this.read_mode == true) {
                    if (this.currentUrl && this.content) {
                        this.contentId = await postUrlTextMessage(this.currentUrl, this.content, this.qType)
                        localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                    }
                }
                else if (this.read_mode == false) {
                    this.startTime.to_second = this.calculateToSeconds(this.startTime.hour, this.startTime.minute, this.startTime.second)
                    this.endTime.to_second = this.calculateToSeconds(this.endTime.hour, this.endTime.minute, this.endTime.second)
                    if ((this.endTime.to_second >= this.startTime.to_second) && this.currentUrl) {
                        this.contentId = await postUrlVideoMessage(this.currentUrl, this.startTime.to_second, this.endTime.to_second, this.qType)
                        localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                    }
                }
                localStorage.setItem('contentId', JSON.stringify({ contentId: this.contentId }))
                this.gotoPage('../../../../HTML/subHTML/QuestionProgramming.html')
            },
            //写死循环会把插件干崩溃，用侦听器吧
            async popProblem() {
                await this.getUrl_async()
                console.log("url:", this.currentUrl)
                await this.isMarkedPages_async()
                console.log("mark:", this.qNum)
                if (this.qNum > 0) {
                    await this.getPreQuestionsByUrl_async()
                    console.log("qList:", this.qList)
                    let positionList = []
                    // 如果qNum不对的话会导致数组越界
                    for (let i = 0; i < this.qNum; i++) {
                        positionList.push(this.qList["questions"][i]['position'])
                    }
                    localStorage.setItem('qLists', JSON.stringify({ 'qLists': positionList }))
                    this.nextPosition = positionList[0]
                    console.log("nextPosition:", this.nextPosition)
                }
            },
            //这个貌似没用，因为监听页面滚动条是contentscript的功能，应该只是测试用的
            moniterLearningProgress() {
                let scrollTop = document.documentElement.scrollTop || document.body.scrollTop
                alert("滚动距离" + scrollTop)
            },
            //弹出chrome自带的通知
            popNotification(notice) {
                // 弹出通知
                if (!("Notification" in window)) {
                    alert("当前浏览器不支持桌面通知")
                } else if (Notification.permission === "granted") {
                    const notification = new Notification(notice)
                } else if (Notification.permission !== "denied") {
                    Notification.requestPermission().then((permission) => {
                        if (permission === "granted") {
                            const notification = new Notification(notice)
                        }
                    })
                }
            },
            //这个函数忘了是干啥的了
            listenToBackground() {
                chrome.runtime.onConnect.addListener((port) => {
                    if (port.name === 'background-sidepanel-link') {
                        port.onMessage.addListener((message) => {
                            console.log(message.toSidePanel)
                        })
                    }
                })
            },
            // 显示当前页面的url
            getUrl() {
                chrome.runtime.sendMessage({ action: 'getUrl' }, (response) => {
                    this.currentUrl = response.url
                })
            },
            getUrl_async() {
                return new Promise((resolve, reject) => {
                    chrome.runtime.sendMessage({ action: 'getUrl' }, (response) => {
                        this.currentUrl = response.url
                        resolve()
                    })
                })
            },
            // // 调整侧边栏是否展开
            // shiftSidebarStatus(){
            //   this.isSidebarOpen = !this.isSidebarOpen
            // },
            //调整可编辑模式
            shiftEditStatus() {
                this.isEditable = !this.isEditable
                this.getUrl()
            },
            // 发送暂停视频指令（未成功）
            pauseVideo() {
                chrome.runtime.sendMessage({ action: 'pauseVideo' })
                console.log("执行")
            },
            //更新content
            updateInnerContent(event) {
                this.content = event.target.innerText
            },
            // //上传文件(不知道这个通信函数能不能用？)
            // uploadFile(event){
            //   const file = event.target.files[0]
            //   uploadFile(file).then(data=>{
            //     console.log("upload file successfully!")
            //   }).catch(error=>{
            //     console.log("upload file failed")
            //   })
            // },
            //转换显示模式（视频还是文本）
            shiftReadMode() {
                this.read_mode = !this.read_mode
            },
            //计算时间为秒
            calculateToSeconds(h, m, s) {
                return 3600 * parseInt(h) + 60 * parseInt(m) + parseInt(s)
            },
            //发送信息
            postMessage() {
                if (!this.image) {
                    if (this.showMode === "chat") {
                        this.createNewChatBox()
                    }
                    else if (this.showMode === "question") {
                        // 很大程度上是防呆设计
                        if ((this.read_mode === true && this.content) || (this.read_mode == false)) {
                            console.log("???")
                            if (this.currentUrl && this.model === "glm") {
                                console.log("!!!")
                                if (this.qType === 0) {
                                    console.log("xxx")
                                    this.generateChoiceQuestion()
                                }
                                else if (this.qType === 1) {
                                    this.generateGapFillingQuestion()
                                }
                                else if (this.qType === 2) {
                                    this.generateShortAnswerQuestion()
                                }
                                else if (this.qType === 3) {
                                    this.generateProgrammingQuestion()
                                }
                                else {
                                    console.log("error")
                                }
                            }
                        }
                    }
                }
                else if (this.image) {
                    this.sendImageToServer()
                }
            },
            // 从原instruction搬运过来的方法
            createNewChatBox() {
                let userInput = this.content;
                this.messages.push({ content: userInput, type: 'user-message' })
                this.userInput = ''
                chatWithModel(userInput).then(data => {
                    let botReply = data.assistant
                    this.messages.push({ content: botReply, type: 'bot-message' })
                    this.$nextTick(() => {
                        const container = document.querySelector('.contact-container')
                        container.scrollTop = container.scrollHeight;
                    })
                }).catch(error => console.error(error))
            },
            // 控制粘贴
            handlePaste(e) {
                const clipboardData = e.clipboardData || window.clipboardData
                if (!clipboardData) {
                    return
                }
                // 如果剪切板中的内容是图片
                if (clipboardData.items && clipboardData.items.length > 0) {
                    for (let i = 0; i < clipboardData.items.length; i++) {
                        if (clipboardData.items[i].type.indexOf('image') > -1) {
                            const blob = clipboardData.items[i].getAsFile()
                            const reader = new FileReader()
                            reader.onload = (event) => {
                                this.image = event.target.result
                            }
                            reader.readAsDataURL(blob)
                            e.preventDefault()
                            break
                        }
                    }
                }
            },
            // 抄的函数，用于发送图片对象
            async sendImageToServer() {
                // 将Base64图片转换为Blob对象
                const response = await fetch(this.image)
                const blob = await response.blob()

                // 创建一个FormData对象并添加图片
                const formData = new FormData()
                formData.append('image', blob, 'image.png')
                postImgMessage(formData)
                    .then(data => {
                        console.log(data)
                    })
                    .catch(error => console.error(error))
            },
            //接收文件的函数
            handleFileUpload(event) {
                this.selectedFile = event.target.files[0];
                console.log(this.selectedFile);
            }
        },
        computed: {
            sideBarWidth() {
                return this.isSidebarOpen ? '250px' : '0'
            }
        },
        mounted() {
            chrome.storage.onChanged.addListener(this.updateContent)
            this.listenToBackground()

            // 监听视频播放进度
            chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
                if (request.currentTime) {
                    this.videoTime = request.currentTime;
                }
            })
            this.popProblem()
            chrome.runtime.onMessage.addListener((request, sender, sendRequest) => {
                if (request.scrollPosition) {
                    this.scrollPostion = parseInt(request.scrollPosition)
                    if (this.scrollPosition === this.nextPosition) {
                        console.log("??????")
                        this.popNotification()
                        let positionList = localStorage.getItem('qLists')
                        localStorage.removeItem('qLists')
                        console.log(positionList)
                    }
                }
            })

            chrome.runtime.sendMessage({ action: 'getUrl' }, (response) => {
                this.currentUrl = response.url
                console.log("url:", this.currentUrl)
            })

        },
        watch: {
            qTypeTmp() {
                this.qType = parseInt(this.qTypeTmp)
            }
        },
        beforeDestroy() {
            chrome.storage.onChanged.removeListener(this.updateContent)
        },
        updated() {
            chrome.runtime.sendMessage({ action: 'getUrl' }, (response) => {
                this.currentUrl = response.url
                console.log("url:", this.currentUrl)
            })
        }
    }

</script>

<template>
    <div class="container">
        <div class="panel">
            <div class="display-region" v-if="showMode==='question'">
                <div class="logo-box">
                    <img class="logo" src="../../../assets/HIT.png" alt="">
                </div>
                <div class="display-box">
                    <div v-if="read_mode == true" class="text-center">我来帮你出题吧</div>
                    <div v-if="read_mode == false" class="time-selector-box">
                        开始时间：
                        <div class="time-selector">
                            <!-- <input type="number" id="time-box" min="0" max="23" :value="startTime.hour" >  -->
                            <input type="number" id="time-box" min="0" max="23" v-model="startTime.hour">
                            <label for="start-hour">时</label>
                            <input type="number" id="time-box" min="0" max="59" v-model="startTime.minute">
                            <label for="start-minute">分</label>
                            <input type="number" id="time-box" min="0" max="59" v-model="startTime.second">
                            <label for="start-second">秒</label>
                        </div>
                        结束时间：
                        <div class="time-selector">
                            <input type="number" id="time-box" min="0" max="23" v-model="endTime.hour">
                            <label for="end-hour">时</label>
                            <input type="number" id="time-box" min="0" max="59" v-model="endTime.minute">
                            <label for="end-minute">分</label>
                            <input type="number" id="time-box" min="0" max="59" v-model="endTime.second">
                            <label for="end-second">秒</label>
                        </div>
                    </div>
                </div>
            </div>
            <div class="chat-display-region" v-else-if="showMode==='chat'">
                <div class="contact-container">
                    <div class="chat-container">
                        <div class="chat-message-wrapper">
                            <div class="bot-avatar">  
                                <img src="../../../../public/img/bot.jpeg" alt="Bot Avatar">  
                            </div>
                            <div class="bot-message">
                                您好，请问有什么能够帮到您的吗？
                            </div>
                        </div>
                        <div v-for="message in messages" class="chat-message-wrapper" :class="{'user-message-wrapper': message.type === 'user-message'}">  
                            <div class="user-message" v-if="message.type === 'user-message'">  
                                {{ message.content }}  
                            </div>  
                            <div class="bot-message" v-else>  
                                {{ message.content }}  
                            </div>  
                            <div class="user-avatar" v-if="message.type === 'user-message'">  
                                <img src="../../../../public/img/user.jpg" alt="User Avatar">  
                            </div>  
                        </div>                       
                    </div>
                </div>
            </div>
            <div class="preInstall-display-region" v-else-if="showMode==='preInstall'">

            </div>
            <div class="btn-box">
                <div class="model-selection-btn-box"><select name="model" id="model" v-model="model">
                        <option>活字3</option>
                        <option>glm</option>
                    </select></div>
                <div class="btn-combination" title="上传文件">
                    <div class="other-btn-box"><button class="other-btn" @click=" this.$refs.fileInput.click()"><i
                                class="bi bi-file-earmark-arrow-up"></i></button></div>
                    <input type="file" class="upload-file-box" ref="fileInput" @change="handleFileUpload">
                </div>
                <div class="btn-combination" title="切换模式">
                    <div class="other-btn-box"><button class="other-btn" @click="shiftReadMode()"><i
                                class="bi bi-shift"></i></button></div>
                    <!-- <div class="other-btn-description">切换</div> -->
                </div>
                <!-- <div class="btn-combination">
            <div class="other-btn-box"><i class="bi bi-link-45deg"></i></div>
            <div class="other-btn-description">链接</div>
          </div>
          <div class="btn-combination">
            <div class="other-btn-box"><i class="bi bi-stopwatch"></i></div>
            <div class="other-btn-description">{{ videoTime }}</div>
          </div>
          <div class="btn-combination">
            <div class="other-btn-box"><i class="bi bi-hourglass-split"></i></div>
            <div class="other-btn-description">{{ scrollPosition }}</div>
          </div> -->
            </div>
            <div class="input">
                <div class="content-box">
                    <textarea class="input-content" v-model="content" placeholder="请选取范围..."
                        @paste="handlePaste"></textarea>
                    <img v-if="image" :src="image" style="height:50px;" />
                    <div class="input-inner-btn-box">
                        <!-- <button class="input-inner-button" @click="postMessage"><i class="bi bi-send"></i></button> -->
                        <button class="input-inner-button" @click="postMessage"><i class="bi bi-send"></i></button>
                    </div>
                </div>
            </div>
            <div class="url-box"> 当前显示页面为:{{ currentUrl }}</div>

        </div>
        <div class="sidebar">
            <div class="big-btn-box" id="btn-1" title="题目模式">
                <input type="radio" id="radio1" name="showMode" value="question" class="big-btn" v-model="showMode">
                <label for="radio1">
                    <div class="big-btn-display"><i class="bi bi-lightbulb"></i></div>
                </label>
            </div>
            <div class="group2">
                <input type="radio" id="group2-option1" name="group2" value="0" class="small-btn-box"
                    v-model="qTypeTmp">
                <label for="group2-option1">
                    <div class="small-btn">选择</div>
                </label>
                <input type="radio" id="group2-option2" name="group2" value="1" class="small-btn-box"
                    v-model="qTypeTmp">
                <label for="group2-option2">
                    <div class="small-btn">填空</div>
                </label>
                <input type="radio" id="group2-option3" name="group2" value="2" class="small-btn-box"
                    v-model="qTypeTmp">
                <label for="group2-option3">
                    <div class="small-btn">简答</div>
                </label>
                <input type="radio" id="group2-option4" name="group2" value="3" class="small-btn-box"
                    v-model="qTypeTmp">
                <label for="group2-option4">
                    <div class="small-btn">编程</div>
                </label>
            </div>
            <div class="big-btn-box" title="对话模式">
                <input type="radio" id="radio2" name="showMode" value="chat" class="big-btn" v-model="showMode">
                <label for="radio2">
                    <div class="big-btn-display"><i class="bi bi-chat-left-text"></i></div>
                </label>
            </div>
            <div class="big-btn-box" title="预设模式">
                <input type="radio" id="radio3" name="showMode" value="preinstall" class="big-btn" v-model="showMode">
                <label for="radio3">
                    <div class="big-btn-display"><i class="bi bi-chat-left-text"></i></div>
                </label>
            </div>
            <div class="frameless-btn-box" id="frameless-btn-1" title="历史记录"><button class="frameless-btn"
                    @click="gotoPage('../../../../HTML/subHTML/HistoryPage.html')"><i class="bi bi-clock"></i></button>
            </div>
            <div class="frameless-btn-box" id="frameless-btn-2" title="登录"><button class="frameless-btn"
                    @click="CreateNewPage('../../../../HTML/subHTML/WelcomePage.html')"><i
                        class="bi bi-door-open"></i></button></div>
            <div class="frameless-btn-box" id="frameless-btn-3" title="设置"><button class="frameless-btn"><i
                        class="bi bi-gear"></i></button></div>

        </div>
    </div>
</template>

<style scoped>
    .container {
        background-color: rgb(246, 246, 246);
        position: relative;
        height: 97vh;
        width: 100%;
        border-radius: 15px;
        /* width: auto; */
        display: flex;
        flex-direction: row;
        box-sizing: border-box;

    }

    .sidebar {
        position: relative;
        width: 45px;
        height: 100%;
        border-color: blueviolet;
        border-radius: 10px;
    }

    .small-btn-box {
        cursor: pointer;
        display: none;
    }

    .small-btn {
        border: 3px solid rgb(246, 244, 244);
        text-align: center;
        margin-top: 1vh;
        border-radius: 10px;
        height: 10%;
        box-sizing: border-box;
        padding: 5px;
        width: 40px;
        margin-left: auto;
        margin-right: auto;
        cursor: pointer;
        box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
        font-weight: bold;
        color: rgb(61, 61, 61);
    }

    input[type="radio"]:checked+label .small-btn {
        color: #388bf8;

    }

    @media screen and (max-height: 270px) {
        .small-btn {
            display: none;
        }
    }

    .big-btn-box {
        position: relative;
        margin-left: auto;
        margin-right: auto;
        margin-top: 2vh;
        margin-bottom: 10px;
        height: 35px;
        width: 35px;
        border-radius: 10px;
        /* border: 1px solid; */
    }

    .big-btn {
        position: absolute;
        height: 100%;
        width: 100%;
        opacity: 0;
        cursor: pointer;
    }

    .big-btn-display {
        height: 100%;
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: center;

    }

    .big-btn-box:hover .big-btn-display {
        transform: scale(1.2);
        transition: 0.3s ease;
        cursor: pointer;
    }

    input[type="radio"]:checked+label .big-btn-display {
        background-color: rgb(255, 255, 255);
        color: rgb(2, 71, 245);
        transform: scale(1.2);
        border-radius: 10px;
        border: dashed 1px;
    }

    .frameless-btn-box {
        height: 8%;
    }

    #btn-1 {
        margin-top: 7;
    }

    #frameless-btn-1 {
        margin-top: 100px;
    }

    .frameless-btn {
        height: 100%;
        width: 90%;
        background-color: transparent;
        border: none;
        font-size: 25px;
        transition: 0.3s ease;
    }

    .frameless-btn:hover {
        transform: scale(1.2);
        cursor: pointer;
    }

    @media screen and (max-height: 500px) {
        #frameless-btn-3 {
            display: none;
        }
    }

    @media screen and (max-height: 455px) {
        #frameless-btn-2 {
            display: none;
        }
    }

    @media screen and (max-height: 415px) {
        #frameless-btn-1 {
            display: none;
        }
    }

    .panel {
        position: relative;
        height: 100%;
        flex-grow: 1;
        background-color: white;
        border-radius: 20px;
        width: 10%;

    }


    .display-region {
        /* background-color: red; */
        overflow-y: hidden;
        width: 100%;
        height: 48%;
        /* border: 1px solid; */
        box-sizing: border-box;
    }

    .chat-display-region {
        overflow-y: auto;
        position: relative;
        width: 100%;
        height: 50%;
        /* border: 1px solid; */
        box-sizing: border-box;

        /* box-sizing: border-box; */
    }

    .contact-container {
        position: relative;
        width: 100%;
        height: 100%;
        /* background-color: antiquewhite; */
    }

    .chat-container {
        position: relative;
        margin-left: auto;
        margin-right: auto;
        /* width: 95%; */
        height: 100%;
        /* border: 1px solid; */
        overflow-y: auto;
    }

    /* .user-message {
        background-color: #43c0ff;
        height: auto;
        width: 70%;
        border: 1px solid;
        color: rgb(248, 248, 248);
        margin-top: 10px;
        margin-left: 20%;
        font-size: 15px;
        border-radius: 20px;
        padding: 10px 20px;
        box-sizing: border-box;
    }

    .bot-message {
        background-color: rgb(246, 246, 246);
        height: auto;
        width: 80%;
        border: 1px solid;
        margin: 10px;
        font-size: 15px;
        border-radius: 20px;
        padding: 10px 20px;
        box-sizing: border-box;
    } */

    .chat-container {  
    display: flex;  
    flex-direction: column;  
    align-items: flex-start;  
    width: 100%; /* 容器宽度 */  
    }  
    
    .chat-message-wrapper {  
        display: flex;  
        align-items: flex-start;  
        margin-bottom: 10px; /* 消息之间的间距 */  
    }  
    
    .bot-avatar{  
        width: 40px; 
        height: 40px;   
        border-radius: 50%;  
        margin-right: 5px;   
    }  
    .user-avatar{
        width: 40px;
        height: 40px;
        border-radius: 50%;
        margin-left: 5px;
        margin-top: 0px;
    }
    
    .bot-avatar img, .user-avatar img {  
        width: 100%;  
        height: auto;  
        border-radius: inherit;  
    }  
    
    .bot-message {  
        background-color: rgb(246, 246, 246);  
        padding: 10px;  
        border-radius: 10px;  
        max-width: 70%; 
        word-wrap: break-word; /* 防止文字溢出 */  
    }  


    
    .user-message-wrapper {  
        align-items: flex-end;   
        margin-left: auto;
        margin-right: 0;
    }  
    
    .user-message {  
        padding: 10px;  
        border-radius: 10px;  
        max-width: 70%; 
        word-wrap: break-word; /* 防止文字溢出 */
        background-color: #43c0ff; /* 用户消息背景色 */  
        color: rgb(248, 248, 248); /* 用户消息文字颜色 */  
        margin-left: auto; 
    }

    .preInstall-display-region {
        width: 100%;
        height: 47%;
        border: 1px solid;
    }

    .logo-box {
        height: 80px;
        width: 90px;
        margin-top: 13vh;
        margin-left: auto;
        margin-right: auto;
    }

    .logo {
        height: 100%;
        width: 100%;
    }

    .btn-box {
        display: flex;
        position: relative;
        width: 100%;
        height: 40px;
        box-sizing: border-box;
        /* margin-bottom: 10px; */
        justify-content: flex-end;
        text-align: center;
        /* border: 1px solid; */
    }

    .display-box {
        margin: 5px;
        width: 95%;
        /* height: calc(100% - 80px); */
        height: (60% - 13vh);
        box-sizing: border-box;
        /* border: 1px solid; */
    }

    #model {
        height: 25px;
        border-radius: 10px;
        background-color: rgb(246, 246, 250);
        border-color: white;
    }

    .model-selection-btn-box {
        margin-top: 12px;
        position: absolute;
        left: 1%;
        height: 25px;
        width: 70px;
        border-radius: 5px;
    }

    .btn-combination {
        /* overflow-y:hidden; */
        /* border: 1px solid; */
        margin-top: 1px;
        /* padding-top: 5%;
  margin-top: auto; */
        position: relative;
        display: flex;
        flex-direction: column;
        cursor: pointer;
        /* padding-bottom: 5px; */
        color: #757575;
    }

    .btn-combination:hover {
        color: black;
        scale: 1.2;
        transition: all 0.3s;
    }

    .other-btn-box {
        height: 90%;
        width: 10%;
        /* border: 1px solid; */
        order: 0;
        text-align: center;
        font-size: 25px;
        cursor: pointer;
    }

    .other-btn {
        height: 100%;
        width: 100%;
        background-color: transparent;
        border: none;
        font-size: 20px;
        cursor: pointer;
    }

    .other-btn:hover {
        color: blue;
        transition: 0.3s ease;
    }

    .other-btn-description {
        height: 30px;
        width: 100%;
        text-align: center;
        border: 1px solid;
    }

    .upload-file-box {
        display: none;
    }

    .time-selector-box {
        margin-left: auto;
        margin-right: auto;
        height: 35%;
        width: 75%;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        margin-top: 10px;
        margin-bottom: 10px;
    }

    .time-selector {
        height: 40%;
        display: flex;
        justify-content: space-between;
        margin-top: 10px;
        margin-bottom: 10px;
    }

    .time-selector input[type="number"] {
        font-size: 23px;
        text-align: center;
        border: none;
    }

    #time-box {
        height: 80%;
        width: 20%;
        border-radius: 10px;
        background-color: transparent;

    }

    .text-center {
        font-size: 20px;
        font-weight: bold;
        text-align: center;
    }



    .input {
        background-color: rgb(246, 246, 246);
        margin-left: auto;
        margin-right: auto;
        margin-top: 10px;
        /* margin-bottom: 10px; */
        position: relative;
        width: 95%;
        height: calc(49% - 78px);
        border: 1px solid #fdfdfd;
        border-radius: 20px;
        overflow-y: auto;
        /* border: 1px solid; */
    }

    .content-box {

        margin: auto;
        width: 90%;
        height: 85%;
        margin-top: 10px;
        /* background-color: black; */
        /* border: 1px solid; */
        border-radius: 20px;
    }

    .input-inner-btn-box {
        z-index: 9999;
        height: 20%;
        width: 45px;
        float: right;
        margin-top: 0px;
        margin-right: 5px;
        border-radius: 20px;
        /* border: 1px solid; */
        /* margin-bottom: 200px; */
    }

    .input-content {
        background-color: rgb(247, 247, 247);
        margin-top: 5px;
        height: 82%;
        width: 100%;
        border: none;
        resize: none;
        overflow: auto;
        white-space: pre-wrap;
        word-wrap: break-word;
    }

    .input-content:focus {
        outline: none;
    }

    .bi {
        font-size: large;
        z-index: 9999;
    }

    .input-inner-button {
        z-index: 9999;
        height: 100%;
        width: 100%;
        margin-right: 1px;
        margin-bottom: 5px;
        border: none;
        /* background-color: aqua; */
        background-color: rgb(247, 247, 247);
        transition: 0.3s ease;
    }

    .input-inner-button:hover {
        transform: scale(1.2);
        color: #388bf8;
        cursor: pointer;
    }

    .url-box {
        background-color: rgb(246, 246, 246);
        margin-top: 5px;
        /* margin-top: 15px; */
        margin-left: auto;
        margin-right: auto;
        width: 95%;
        height: 28px;
        /* margin-top: 20px; */
        padding: 5px;
        /* border: 2px solid rgb(246, 246, 246); */
        border-radius: 10px;
        box-sizing: border-box;
        overflow: hidden;
        white-space: nowrap;
        text-overflow: ellipsis;
        overflow-y: hidden;
    }
</style>