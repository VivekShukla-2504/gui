#include <iostream>
#include <iomanip>
using namespace std;

int main() {

  int i,j,len,start,end;
  int n=9;

  //cout<<"\n please enter  any number for print=";
  //cin>>n;
  len=2*n-1;
  start=0;
  end=len-1;
  int a[len][len];
  cout<<"\n----- rectangle pattern---\n";
  while(n!=0)
  {
  for(i=start;i<=end;i++)
    {
      for(j=start;j<=end;j++)
        {
          if( i==start||i==end||j==start||j==end)
          {
            a[i][j]=n;
            
          }
        }
    }
    ++start;
    --end;
    --n;
  }
  for(i=0;i<len;i++)
    {
      for(j=0;j<len;j++)
        {
          cout<<a[i][j]<<" ";
        }
    cout<<endl;
      }
  return 0;
  }







