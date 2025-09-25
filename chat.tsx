import 'react';
import './App.css'

export const chat_container: ()=>{
    const chat_box: Getuser()=>{
  
        return " What do you want?"
    }
    if (chat_box == True)=()=>{
        return <div id="chat-box"> " what kind of tea you want?"</div>; // example
    else {
        return <tag> "Error! Type Something"</tag>;
    };
    const fetchResponse: Get(chat_box) {
        if (chat_box== False) return <div> "Please enter a message."</div>;
     else{
        if (chat_box== True){
            return <tag 'Processing your request..."/tag>;
        }try{
            fetchResponse(chat_box);
            postMessageToChatBox('You: ' + message);
        
        catch (chat_box == False) {
            return 'Error occurred while processing your request.';
        };
    };

};

export default App;
