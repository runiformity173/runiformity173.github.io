// run the following in the terminal of the compendium
const dist = {"EOS":0};
let count = 1;
for (const d in DATATYPES) {
    const datatype = DATATYPES[d];
    for (const item of datatype.allItems) {
        let str = datatype.getName(item);
        let lastWorkingStr = str;
        str = str.split("--")[0];
        if (datatype.getByName(str) == item) {
            while (datatype.getByName(str) == item && str) {
                lastWorkingStr = str;
                str = str.slice(0,-1);
            }
            str = lastWorkingStr;
            while (datatype.getByName(str) == item && str) {
                lastWorkingStr = str;
                str = str.slice(1);
            }
        }
        for (const i of lastWorkingStr) dist[i] = dist[i] + 1 || 1;
        count += 1;
        dist["EOS"] += 1;
        if (count%1000 == 0) console.log(count);
    }
}
console.log(dist);