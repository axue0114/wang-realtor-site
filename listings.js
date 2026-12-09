/* 物件資料：新增物件時在陣列裡加一筆即可。
   f：'售' 或 '租'；price：售為總價（萬），租為月租（萬/月）
   z：生活圈代碼 sanjing 三井、jlf 家樂福、old 舊市區、nanshi 南勢、liyuan 麗園、g1 工一、north 北側、cg 長庚、a7ls 樂善、a7post 郵政物流、a7cbd 中心商業、a7wq 文青國小、a7ntsu 體育大學
   photos：照片路徑陣列（例 'listings/p001/1.jpg'），plan：格局圖路徑；留空會顯示示意圖
   sample：true 代表示範資料 */
window.LISTINGS=[
 {id:'demo1',sample:true,f:'售',title:'A7 新成屋 採光兩房平車',comm:'示範社區 A',z:'a7wq',type:'電梯大樓',price:1180,ping:29.6,inner:20.1,rooms:2,layout:'2房2廳1衛',floor:'12F／24F',age:1,park:'坡道平面',fee:2400,share:32,intro:'文青國小旁新成屋，雙面採光、前後陽台，坡道平面車位，步行可到 A7 商圈。',photos:[],plan:'',src:''},
 {id:'demo2',sample:true,f:'售',title:'A7 近體育大學站 三房',comm:'示範社區 B',z:'a7ntsu',type:'電梯大樓',price:1580,ping:38.2,inner:25.8,rooms:3,layout:'3房2廳2衛',floor:'9F／22F',age:3,park:'坡道平面',fee:3100,share:33,intro:'步行到 A7 體育大學站，方正三房，適合小家庭。',photos:[],plan:'',src:''},
 {id:'demo3',sample:true,f:'售',title:'長庚旁 景觀三房',comm:'示範社區 C',z:'cg',type:'電梯大樓',price:1880,ping:40.5,inner:27.3,rooms:3,layout:'3房2廳2衛',floor:'17F／26F',age:6,park:'坡道機械',fee:3600,share:33,intro:'近林口長庚與 A8 站，高樓層景觀，醫護家庭首選。',photos:[],plan:'',src:''},
 {id:'demo4',sample:true,f:'售',title:'A9 林口站 生活圈四房',comm:'示範社區 D',z:'sanjing',type:'電梯大樓',price:2480,ping:52.8,inner:35.6,rooms:4,layout:'4房2廳2衛',floor:'15F／28F',age:9,park:'坡道平面',fee:4500,share:34,intro:'三井 Outlet 商圈，近 A9 林口站與國道1號，大坪數四房。',photos:[],plan:'',src:''},
 {id:'demo5',sample:true,f:'租',title:'A7 全新兩房 家電齊全',comm:'示範社區 E',z:'a7cbd',type:'電梯大樓',price:1.8,ping:27.0,inner:18.2,rooms:2,layout:'2房1廳1衛',floor:'8F／21F',age:1,park:'',fee:0,share:32,intro:'家電家具齊全，拎包入住，管理費含在租金內。',photos:[],plan:'',src:''},
 {id:'demo6',sample:true,f:'租',title:'長庚旁一房 醫護通勤首選',comm:'示範社區 F',z:'cg',type:'電梯大樓',price:1.4,ping:18.3,inner:12.5,rooms:1,layout:'1房1廳1衛',floor:'10F／23F',age:5,park:'',fee:0,share:31,intro:'近林口長庚，步行可到 A8 站。',photos:[],plan:'',src:''}
];
