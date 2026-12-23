from pathlib import Path
base=Path('.ui/referral/smali')
def inject(file,anchor,body):
 p=base/(file+'.smali')
 s=p.read_text()
 if body in s:return
 assert s.count(anchor)==1, file
 p.write_text(s.replace(anchor,anchor+'\n'+body))
inject('c56','    iget-object v1, p0, Lfzc$c;->a:Ljava/lang/String;', '''    invoke-static {}, Lru/local/mcd/SearchBar;->local()Z
    move-result p1
    if-eqz p1, :keep_server
    const/4 v1, 0x0
    :keep_server''')
inject('fzc$g','    check-cast v8, Lrwd;', '''    iget-object v9, v8, Lrwd;->h:Ljava/lang/Double;
    iget-boolean v10, v8, Lrwd;->k:Z
    iget-boolean v11, v8, Lrwd;->n:Z
    invoke-static {v9, v10, v11}, Lru/local/mcd/SearchBar;->accept(Ljava/lang/Double;ZZ)Z
    move-result v9
    if-eqz v9, :cond_6''')
inject('fzc$g','    iget-object v11, v8, Lrwd;->c:Ljava/lang/String;', '''    invoke-static {v11}, Lru/local/mcd/SearchBar;->index(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v11''')

# Mirror the existing summed quantity, without modifying either LiveData result.
for file in ['m07','or4']:
 p=base/(file+'.smali')
 s=p.read_text()
 marker='    invoke-static {v0}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;'
 observer='    invoke-static {v0}, Lru/local/mcd/MenuPrice;->observeUnits(I)V'
 assert s.count(marker)==1 and 'CartItem;->b()I' in s
 if observer not in s:p.write_text(s.replace(marker,observer+'\n'+marker))
