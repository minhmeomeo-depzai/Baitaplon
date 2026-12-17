#include <stdio.h>
#include <stdlib.h>
int cmp_ll(const void *x,const void*y){
    long long a = *(const long long*)x;
    long long b = *(const long long*)y;
    return (a > b) - (a < b);
}
int main(){
    int t;
    if (scanf("%d",&t) != 1) return 0; 
    long long a [5005];
    while (t--) {
        int n;
        scanf("%d",&n);
        for (int i = 0; i < n; i ++) {
            scanf("%lld",& a[i]);
        }
        qsort(a,n,sizeof(long long), cmp_ll);
        int ok = 0;
        for (int i = n - 1; i >= 2 && ! ok; i--){
            long long target = a[i] * a[i];
            int l = 0, r = i - l;
            while (l<r){
                long long sum = a[l]* a[l] + a[r];
                if (sum == target){
                    ok = 1;
                    break;
                }
                if (sum == target) l++;
                else r--;
            }
        }
        printf(ok ? "YES\n" : "NO\n");
    }
    return 0;
}