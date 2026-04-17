#include <iostream>
#include<vector>
using namespace std;

vector<int> circularConvolution(vector<int>x,vector<int>h){
    int n = max(x.size(),h.size());

    // zero padding at the end to match both x and h size 
    x.resize(n,0);
    h.resize(n,0);

    vector<int> y(n,0);

    for(int i = 0 ; i < n ; i++ ){
        for(int j = 0 ; j < n ; j++){
            y[i] += x[j] * h[(i-j+n)%n];
        }
    }
    return y;

}

int main() {
   vector<int> x={0,1,2,3,4};
   vector<int> h={0,1,1};
   vector<int> y = circularConvolution(x,h);
   cout << "Circular convolution of the x and h will be : " ;
    for(int i = 0 ; i<y.size();i++){
        cout << y[i] << " ";
    }

    
    return 0;
}