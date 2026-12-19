<?php
defined('ABSPATH') || exit;
add_action('after_setup_theme',function(){
 add_theme_support('title-tag');
 add_theme_support('post-thumbnails');
});
add_action('wp_enqueue_scripts',function(){
 wp_enqueue_style('tx-lock',get_stylesheet_uri(),[],wp_get_theme()->get('Version'));
});
function tx_catalog(){
 static $pages;
 return $pages ??= json_decode(file_get_contents(__DIR__.'/pages.json'),true);
}
function tx_page(){
 if (!is_page()) return [];
 $key=get_post_meta(get_queried_object_id(),'_tx_key',true);
 return $key ? (tx_catalog()[$key==='tx-home'?'':$key] ?? []) : [];
}
function tx_area($name){
 $state=['@type'=>'State','name'=>'Texas','containedInPlace'=>['@type'=>'Country','name'=>'US']];
 return $name==='Texas' ? $state : ['@type'=>'City','name'=>$name,'containedInPlace'=>$state];
}
function tx_render($html){
 return str_replace(['@ROOT@','@ASSET@'],[esc_url(home_url('/')),esc_url(get_template_directory_uri().'/')],$html);
}
add_filter('pre_get_document_title',function($title){
 $p=tx_page();
 return ($p && !defined('WPSEO_VERSION') && !defined('RANK_MATH_VERSION')) ? esc_html($p['title']) : $title;
});
add_action('wp_head',function(){
 $p=tx_page();
 if (!$p) return;
 if (!defined('WPSEO_VERSION') && !defined('RANK_MATH_VERSION'))
  echo '<meta name="description" content="'.esc_attr(html_entity_decode($p['description'])).'">';
 $biz=['@type'=>'Locksmith','@id'=>home_url('/#business'),'name'=>'TX Lock & Key LLC','sameAs'=>['https://maps.app.goo.gl/rCT24MXNNtsQ9Aq46?g_st=ic'],'telephone'=>'+12105506890','url'=>home_url('/'),'areaServed'=>array_map('tx_area',['Dallas','Fort Worth','Denton','Aubrey','El Paso','Tyler','San Antonio'])];
 $graph=[$biz];
 if (!defined('WPSEO_VERSION') && !defined('RANK_MATH_VERSION')){
  $url=get_permalink(get_queried_object_id());
  foreach(['og:type'=>'website','og:title'=>$p['title'],'og:description'=>html_entity_decode($p['description']),'og:url'=>$url,'og:site_name'=>'TX Lock & Key LLC'] as $prop=>$value){
   echo '<meta property="'.esc_attr($prop).'" content="'.esc_attr($value).'">';
  }
  if (!is_front_page()){
   $crumbs=[['@type'=>'ListItem','position'=>1,'name'=>'Home','item'=>home_url('/')]];
   $parent=$p['service'] ? 'services' : ($p['area']!=='Texas' ? 'service-areas' : '');
   if ($p['service'] && $p['area']!=='Texas'){
    $crumbs[]=['@type'=>'ListItem','position'=>2,'name'=>$p['area'],'item'=>home_url('/locksmith-'.sanitize_title($p['area']).'-tx/')];
   } elseif ($parent) $crumbs[]=['@type'=>'ListItem','position'=>2,'name'=>$parent==='services'?'Services':'Service areas','item'=>home_url('/'.$parent.'/')];
   $crumbs[]=['@type'=>'ListItem','position'=>count($crumbs)+1,'name'=>get_the_title(get_queried_object_id()),'item'=>$url];
   $graph[]=['@type'=>'BreadcrumbList','itemListElement'=>$crumbs];
  }
 }
 if ($p['service'] || $p['area']!=='Texas') $graph[]=['@type'=>'Service','serviceType'=>$p['service']?:'Mobile locksmith','provider'=>['@id'=>$biz['@id']],'areaServed'=>tx_area($p['area']),'url'=>get_permalink(get_queried_object_id())];
 echo '<script type="application/ld+json">'.wp_json_encode(['@context'=>'https://schema.org','@graph'=>$graph],JSON_HEX_TAG).'</script>';
});
add_action('admin_menu',function(){
 add_theme_page('TX site setup','TX site setup','manage_options','tx-setup','tx_setup');
});
function tx_setup(){
 if (!current_user_can('manage_options') || !current_user_can('publish_pages')) return;
 echo '<div class="wrap"><h1>TX Lock &amp; Key setup</h1><p>Run on a fresh staging installation with Post name permalinks. This publishes missing pages and assigns the new homepage. Existing pages are skipped. Review coverage, phone, license and specialty work before launch.</p>';
 if (isset($_POST['tx_build'])){
  check_admin_referer('tx_build');
  if (get_option('permalink_structure')!=='/%postname%/' || !current_user_can('unfiltered_html')){
   echo '<p>Choose Post name under Settings → Permalinks and use an administrator with unfiltered HTML access before setup.</p>';
   return;
  }
  foreach(tx_catalog() as $key=>$p){
   $slug=$key?:'tx-home';
   if (get_page_by_path($slug)){
    echo '<p>Skipped existing '.esc_html($slug).'</p>';
    continue;
   }
   $id=wp_insert_post(['post_type'=>'page','post_status'=>'publish','post_name'=>$slug,'post_title'=>explode(' | ',$p['title'])[0],'post_content'=>'<!-- wp:html -->'.tx_render($p['body']).'<!-- /wp:html -->','meta_input'=>['_tx_key'=>$slug,'_yoast_wpseo_title'=>$p['title'],'_yoast_wpseo_metadesc'=>html_entity_decode($p['description'])]],true);
   if (is_wp_error($id)){
    echo '<p>'.esc_html($slug.' '.$id->get_error_message()).'</p>';
    continue;
   }
   if (!$key){
    update_option('page_on_front',$id);
    update_option('show_on_front','page');
   }
   echo '<p>Published '.esc_html($slug).'</p>';
  }
 }
 echo '<form method="post">';
 wp_nonce_field('tx_build');
 submit_button('Publish missing pages and set new homepage','primary','tx_build');
 echo '</form></div>';
}
