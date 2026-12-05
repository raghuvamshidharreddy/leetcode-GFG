class Solution {
    public int minimumTotal(List<List<Integer>> triangle) {
        // for i in range(len(triangle)-2,-1,-1):
        //     for j in range(len(triangle[i])):
        //         below=triangle[i+1][j]
        //         belowright=triangle[i+1][j+1]
        //         triangle[i][j]+=min(below,belowright)
        // return triangle[0][0]

        for(int i=triangle.size()-2;i>=0;i--){
            for(int j=0;j<triangle.get(i).size();j++){
                int below=triangle.get(i+1).get(j);
                int belowright=triangle.get(i+1).get(j+1);
                 triangle.get(i).set(j,triangle.get(i).get(j) + Math.min(below, belowright));
            }
        }
        return triangle.get(0).get(0);
    }
}