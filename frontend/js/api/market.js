async function loadPairs(){

    const response = await fetch(API+"pairs/");

    const data = await response.json();

    console.log(data);

}

loadPairs();