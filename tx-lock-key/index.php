<?php defined('ABSPATH') || exit; ?>
<!doctype html><html <?php language_attributes(); ?>><head>
<meta charset="<?php bloginfo('charset'); ?>"><meta name="viewport" content="width=device-width,initial-scale=1">
<?php wp_head(); ?></head><body <?php body_class(); ?>>
<?php wp_body_open(); echo tx_render(file_get_contents(__DIR__.'/top.html')); ?>
<main>
<?php if (have_posts()): while(have_posts()): the_post();
if(tx_page()){ the_content(); }
else { ?><article class="wrap"><h1><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h1><?php the_content(); ?></article><?php }
endwhile; the_posts_navigation(); else: ?>
<section class="wrap"><h1>Page not found</h1><a href="<?php echo esc_url(home_url('/services/')); ?>">Find a locksmith near me</a></section>
<?php endif; ?></main>
<?php echo tx_render(file_get_contents(__DIR__.'/bottom.html')); wp_footer(); ?></body></html>
