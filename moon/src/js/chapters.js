// The four chapters: which parts of the world belong to each of them, and what they are called.
export const CHAP={1:{n:'달그늘 초등학교',s:'학교',z:[1,2,3,4],next:'달그늘 아파트'},2:{n:'달그늘 아파트',s:'아파트',z:[5,6,7],next:'달그늘 병원'},3:{n:'달그늘 병원',s:'병원',z:[8,9,10],next:'달그늘 공원'},4:{n:'달그늘 공원묘지',s:'공원묘지',z:[11,12],next:''}};
export const LAST=2;            // the last chapter that is finished
export const chOf=z=>z<5?1:z<8?2:z<11?3:4;
/** which part of its chapter: 1, 2, 3 ... */
export const ord=z=>CHAP[chOf(z)].z.indexOf(z)+1;
/** the later the chapter, the better he is at it */
export const hard=z=>ord(z)-1+(chOf(z)-1)*.8;
export const outside=z=>z===4||z>=11;
export const PART={1:'1·2층',2:'3·4층',3:'5층',4:'학교 밖',5:'지하와 1층',6:'7·8층',7:'없는 층',8:'1·2층',9:'지하',10:'3·4층',11:'공원',12:'옛 묘지'};
/** how each lift stop is called, and the number over the door */
export const STOP={1:['1층','1'],2:['3층','3'],3:['5층','5'],5:['지하 1층','B1'],6:['7층','7'],7:['없는 층','?'],8:['1층','1'],9:['지하 1층','B1'],10:['3층','3'],11:['공원',''],12:['묘지','']};
