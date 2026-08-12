class Solution {
    public String reverseWords(String s) {
        String[] words=s.split(" ");
        StringBuilder res = new StringBuilder();

        for (int i=0;i<words.length-1;i++){
            StringBuilder rev= new StringBuilder(words[i]);
            res.append(rev.reverse());
            res.append(" ");

        }
        StringBuilder rev = new StringBuilder(words[words.length-1]);
        res.append(rev.reverse());
        return res.toString();
    }
}