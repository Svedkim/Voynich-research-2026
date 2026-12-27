/* Isolated scan decoder. Unsigned 8/16-bit grey or RGB, strips or tiles. */
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
typedef void TIFF;
extern TIFF *TIFFOpen(const char *,const char *);
extern void TIFFClose(TIFF *);
extern int TIFFGetField(TIFF *,uint32_t,...);
extern int TIFFGetFieldDefaulted(TIFF *,uint32_t,...);
extern int TIFFReadScanline(TIFF *,void *,uint32_t,uint16_t);
extern int TIFFIsTiled(TIFF *);
extern int64_t TIFFTileSize(TIFF *);
extern int64_t TIFFScanlineSize(TIFF *);
extern int64_t TIFFReadTile(TIFF *,void *,uint32_t,uint32_t,uint32_t,uint16_t);
extern uint16_t TIFFNumberOfDirectories(TIFF *);
static int channel(uint8_t *p,int b,int k){
    return b==8 ? p[k] : (((uint16_t*)p)[k]+128)/257;
}
int decode(const char *name,uint32_t *tags,uint8_t *dst){
    TIFF *f=TIFFOpen(name,"r");
    if(!f) return -1;
    uint32_t w=0,h=0,tw=0,th=0;
    uint16_t bits=0,ch=0,photo=65535,format=0,plane=0,ori=0,compression=0;
    int rc=0;
    TIFFGetField(f,256,&w); TIFFGetField(f,257,&h);
    TIFFGetFieldDefaulted(f,258,&bits); TIFFGetFieldDefaulted(f,277,&ch);
    TIFFGetField(f,262,&photo); TIFFGetFieldDefaulted(f,339,&format);
    TIFFGetFieldDefaulted(f,284,&plane); TIFFGetFieldDefaulted(f,274,&ori);
    TIFFGetFieldDefaulted(f,259,&compression);
    uint32_t info[]={w,h,bits,ch,photo,format,plane,ori,compression,TIFFNumberOfDirectories(f)};
    memcpy(tags,info,sizeof(info));
    if(!w||!h||(uint64_t)w*h>150000000||info[9]!=1){rc=-2;goto done;}
    if((bits!=8&&bits!=16)||plane!=1||format!=1||ori<1||ori>8||
       !((photo<=1&&ch==1)||(photo==2&&ch==3))){rc=1;goto done;}
    if(!dst)goto done;
    int tiled=TIFFIsTiled(f);
    tw=w;th=1;
    if(tiled){TIFFGetField(f,322,&tw);TIFFGetField(f,323,&th);}
    int64_t size=tiled?TIFFTileSize(f):TIFFScanlineSize(f);
    int step=bits/8*ch;
    if(!tw||!th||size<=0||size>1000000000||size!=(int64_t)tw*th*step){rc=-3;goto done;}
    uint8_t *buf=malloc((size_t)size);
    if(!buf){rc=-4;goto done;}
    for(uint32_t y=0;y<h && !rc;y+=th)for(uint32_t x=0;x<w;x+=tw){
        if(tiled?TIFFReadTile(f,buf,x,y,0,0)<size:TIFFReadScanline(f,buf,y,0)!=1){rc=-5;break;}
        for(uint32_t j=0;j<th&&y+j<h;j++)for(uint32_t i=0;i<tw&&x+i<w;i++){
            uint8_t *v=buf+((size_t)j*tw+i)*step;
            int r=channel(v,bits,0);
            dst[(size_t)(y+j)*w+x+i]=ch==1?(photo==0?255-r:r):
                (299*r+587*channel(v,bits,1)+114*channel(v,bits,2)+500)/1000;
        }
    }
    free(buf);
done:
    TIFFClose(f);return rc;
}
/* Zero-padded mask. Foreground enters as 1, visited as 2. */
int clean(uint8_t *pixels,int stride,int n){
    int *queue=malloc((size_t)n*sizeof(int));
    if(!queue)return -1;
    int d[8]={-stride-1,-stride,-stride+1,-1,1,stride-1,stride,stride+1};
    for(int i=0;i<n;i++)if(pixels[i]==1){
        int end=1; queue[0]=i; pixels[i]=2;
        for(int j=0;j<end;j++){
            int pos=queue[j];
            for(int k=0;k<8;k++){
                int v=pos+d[k];
                if(pixels[v]==1){pixels[v]=2;queue[end++]=v;}
            }
        }
        if(end<9)for(int j=0;j<end;j++)pixels[queue[j]]=0;
    }
    free(queue);
    return 0;
}
